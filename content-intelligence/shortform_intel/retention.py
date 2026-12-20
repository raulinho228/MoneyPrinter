"""Second-by-second retention analysis of a script or transcript (Phase 4).

The analyser builds a per-second timeline and runs rules that flag the places viewers are
likely to leave: a slow first second, a greeting instead of a hook, long static stretches,
speech that is too fast or too slow, on-screen text too short to read, open loops that are
never paid off, stretches with no open question, a payoff that comes too early, a long tail
after the payoff, filler words and repeated lines. See frameworks/retention-analysis.md.

Every rule is a heuristic [H] with an evidence note in data/retention_rules.json. The output
is a list of things to check, not a prediction of retention.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional

from . import DATA_DIR, textutil
from .script import Beat, Script

RULES_FILE = DATA_DIR / "retention_rules.json"
SEVERITY_ORDER = {"high": 0, "medium": 1, "low": 2, "info": 3, "good": 4}


def load_rules(path: Path = RULES_FILE) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


@dataclass
class Flag:
    rule: str
    severity: str
    time: float
    message: str
    fix: str
    evidence: str = "H"

    def to_dict(self) -> dict:
        return {
            "rule": self.rule,
            "severity": self.severity,
            "time": round(self.time, 1),
            "message": self.message,
            "fix": self.fix,
            "evidence": self.evidence,
        }


@dataclass
class Second:
    t: int
    words: float = 0.0
    visual_change: bool = False
    since_change: float = 0.0
    text_on_screen: bool = False
    open_loops: int = 0
    after_payoff: bool = False
    risk: float = 0.0
    beat: int = -1


@dataclass
class RetentionReport:
    title: str
    duration: float
    timed: bool
    beats: List[Beat]
    seconds: List[Second]
    flags: List[Flag]
    stats: Dict[str, float]
    hook: dict
    estimates: Dict[str, dict] = field(default_factory=dict)

    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "duration": round(self.duration, 1),
            "timing": "from source" if self.timed else "estimated from word count",
            "stats": {k: (round(v, 2) if isinstance(v, float) else v) for k, v in self.stats.items()},
            "hook": self.hook,
            "flags": [f.to_dict() for f in self.flags],
            "timeline": [
                {
                    "t": s.t,
                    "words": round(s.words, 1),
                    "visual_change": s.visual_change,
                    "since_change": round(s.since_change, 1),
                    "open_loops": s.open_loops,
                    "after_payoff": s.after_payoff,
                    "risk": round(s.risk, 2),
                }
                for s in self.seconds
            ],
            "beats": [b.to_dict() for b in self.beats],
            "score_estimates": self.estimates,
        }


def _loop_events(beats: List[Beat]) -> None:
    """Add implicit loop opens (questions/teasers) and payoffs (answer cues) to beats.

    Implicit loops are named ``q<beat index>``; an implicit payoff cue closes the oldest open
    implicit loop. Explicit markers in the script always take precedence.
    """
    explicit = any(b.opens or b.payoffs or b.closes for b in beats)
    if explicit:
        return
    pending: List[str] = []
    for beat in beats:
        line = " ".join(p for p in (beat.vo, beat.text) if p)
        if not line:
            continue
        if textutil.has_payoff_cue(line):
            ident = pending.pop(0) if pending else "answer"
            beat.payoffs.append(ident)
            beat.closes.append(ident)
        if textutil.has_loop_cue(line):
            ident = f"q{beat.index}"
            beat.opens.append(ident)
            pending.append(ident)


def analyze(script: Script, rules: Optional[dict] = None, platform_max: Optional[float] = None) -> RetentionReport:
    rules = rules or load_rules()
    beats = script.beats
    flags: List[Flag] = []
    duration = script.duration
    if not beats or duration <= 0:
        return RetentionReport(script.title, 0.0, script.timed, beats, [], [
            Flag("R00", "high", 0, "The script has no beats.", "Add lines of voiceover or visuals.")
        ], {}, {"line": "", "signals": {}, "score": 1.0})

    _loop_events(beats)
    title = script.title or "Untitled"
    speech = rules["speech"]
    hook_rules = rules["hook"]
    visual_rules = rules["visual"]

    # ------------------------------------------------------------------ hook window
    first_content = min(
        (b.start for b in beats if (b.vo or b.text or b.visual) and not b.pause), default=0.0
    )
    if first_content > hook_rules["first_event_by"]:
        flags.append(Flag(
            "R01", "high", 0.0,
            f"Nothing is said or shown until {first_content:.1f}s.",
            "Start on the first meaningful frame and line; delete intros, fades and silence.",
            hook_rules["evidence"],
        ))
    opening_vo = " ".join(
        b.vo for b in beats if b.start is not None and b.start < hook_rules["promise_window"] and b.vo
    )
    opening_text = " ".join(
        b.text for b in beats if b.start is not None and b.start < hook_rules["promise_window"] and b.text
    )
    opening = opening_vo or opening_text
    topic = script.meta.get("topic") or script.meta.get("title", "")
    hook = textutil.hook_signals(opening, topic=topic)
    if hook["signals"].get("greeting_or_meta"):
        flags.append(Flag(
            "R02", "high", 0.0,
            f"Opens with a greeting or meta-talk: \"{hook['line'][:60]}\".",
            "Cut the greeting. Open with the most surprising, specific line in the script.",
            hook_rules["evidence"],
        ))
    elif hook["score"] < 5.5:
        flags.append(Flag(
            "R03", "medium", 0.0,
            f"The opening line has few hook signals (heuristic {hook['score']}/10): \"{hook['line'][:60]}\".",
            "Add specificity (a number, a name, an object), a contrast or a question; keep it under 15 words.",
            hook_rules["evidence"],
        ))
    if topic and not hook["signals"].get("topic_named") and opening:
        topic_words = textutil.stems(topic)
        early_words = textutil.stems(opening + " " + opening_text)
        if topic_words and not topic_words & early_words:
            flags.append(Flag(
                "R04", "medium", 0.0,
                "The topic is not named or shown in the first 3 seconds.",
                "Make the subject explicit early (word, on-screen text or image) so the right viewers stay.",
                hook_rules["evidence"],
            ))
    if opening_vo and not opening_text:
        flags.append(Flag(
            "R21", "medium", 0.0,
            "The hook lives only in the voiceover: viewers watching with sound off get no hook.",
            "Put the hook (or its key words) on screen as text in the first second.",
            "O",
        ))
    for beat in beats:
        if beat.start is not None and beat.start < hook_rules["cta_window"]:
            phrases = textutil.cta_phrases(beat.vo + " " + beat.text)
            if phrases:
                flags.append(Flag(
                    "R05", "medium", beat.start,
                    f"Call to action before the viewer has received any value (\"{phrases[0]}\").",
                    "Move follow/subscribe asks after the payoff, or drop them.",
                    "O",
                ))
                break

    # ------------------------------------------------------------------ speech rate
    for beat in beats:
        if beat.pause or beat.duration < 1.0 or not beat.words:
            continue
        wps = beat.words / beat.duration
        if wps > speech["fast_wps"]:
            flags.append(Flag(
                "R07", "medium", beat.start or 0.0,
                f"Very fast speech: {wps:.1f} words/s ({wps * 60:.0f} wpm).",
                "Cut words rather than speeding up; or give this line more time on screen.",
                speech["evidence"],
            ))
        elif wps < speech["slow_wps"] and beat.duration > 2.0 and script.timed:
            flags.append(Flag(
                "R07b", "low", beat.start or 0.0,
                f"Slow stretch: {wps:.1f} words/s over {beat.duration:.1f}s.",
                "Tighten pauses, or fill the time with something to watch.",
                speech["evidence"],
            ))
    for beat in beats:
        for sentence in textutil.sentences(beat.vo):
            if textutil.word_count(sentence) > speech["max_sentence_words"]:
                flags.append(Flag(
                    "R08", "low", beat.start or 0.0,
                    f"Long spoken sentence ({textutil.word_count(sentence)} words).",
                    "Split it: one idea per sentence reads better aloud.",
                    "O",
                ))

    # ------------------------------------------------------------------ density
    for beat in beats:
        nums = textutil.numbers(beat.vo)
        names = textutil.proper_nouns(beat.vo)
        if beat.duration and len(nums) + len(names) >= 4 and beat.words / max(beat.duration, 0.1) > 2.8:
            flags.append(Flag(
                "R09", "low", beat.start or 0.0,
                f"Information spike: {len(nums)} numbers and {len(names)} names in {beat.duration:.1f}s.",
                "Keep the one number that matters; show the others on screen or cut them.",
                "M",
            ))

    # ------------------------------------------------------------------ on-screen text
    cps = rules["reading"]["chars_per_second"]
    for beat in beats:
        if beat.text and beat.duration:
            needed = len(beat.text) / cps
            if needed > beat.duration + 0.25:
                flags.append(Flag(
                    "R10", "medium", beat.start or 0.0,
                    f"On-screen text needs ~{needed:.1f}s to read but is up for {beat.duration:.1f}s.",
                    "Shorten the text or hold it longer.",
                    rules["reading"]["evidence"],
                ))

    # ------------------------------------------------------------------ loops and payoff
    open_loops: Dict[str, float] = {}
    payoff_times: List[float] = []
    payoff_end = 0.0
    for beat in beats:
        for ident in beat.opens:
            open_loops.setdefault(ident, beat.start or 0.0)
        for ident in beat.closes:
            open_loops.pop(ident, None)
        if beat.payoffs:
            payoff_times.append(beat.start or 0.0)
            payoff_end = max(payoff_end, beat.end or 0.0)
    for ident, opened in open_loops.items():
        explicit = not ident.startswith("q")
        flags.append(Flag(
            "R11", "high" if explicit else "medium", opened,
            f"Loop '{ident}' opened at {opened:.1f}s is never paid off."
            + ("" if explicit else " (detected from a question or teaser; check by hand)"),
            "Answer every question you raise, or remove the tease.",
            "O",
        ))
    last_payoff = max(payoff_times) if payoff_times else None
    payoff_rules = rules["payoff"]
    if last_payoff is None:
        flags.append(Flag(
            "R15", "medium", duration,
            "No payoff found (no {payoff} marker and no answer cue).",
            "Mark the payoff with {payoff} or make sure the video clearly delivers what the hook promised.",
            payoff_rules["evidence"],
        ))
    else:
        tail = duration - payoff_end
        if last_payoff < payoff_rules["early_fraction"] * duration and tail > 5:
            flags.append(Flag(
                "R13", "medium", last_payoff,
                f"The last payoff lands at {last_payoff:.1f}s of {duration:.1f}s; {tail:.1f}s follow it.",
                "Move the payoff later (hold the answer) or end the video sooner.",
                payoff_rules["evidence"],
            ))
        elif tail > max(payoff_rules["max_tail_seconds"], payoff_rules["max_tail_fraction"] * duration):
            flags.append(Flag(
                "R14", "medium", duration - tail,
                f"{tail:.1f}s of video after the payoff.",
                "End within a second or two of the payoff; fold any CTA into the payoff line.",
                payoff_rules["evidence"],
            ))

    # ------------------------------------------------------------------ setup weight
    setup_rules = rules["setup"]
    setup_time = sum(b.duration for b in beats if b.section in setup_rules["setup_sections"])
    if beats and setup_time > setup_rules["max_setup_fraction"] * duration:
        flags.append(Flag(
            "R19", "medium", 0.0,
            f"Setup sections take {setup_time:.1f}s ({setup_time / duration:.0%}) of the video.",
            "Cut context to what the viewer needs to feel the stakes; start nearer the conflict.",
            setup_rules["evidence"],
        ))

    # ------------------------------------------------------------------ filler / redundancy
    fillers = []
    for beat in beats:
        fillers += textutil.filler_phrases(beat.vo)
    if len(fillers) >= 3:
        saved = len(fillers) * 0.4
        common = sorted(set(fillers), key=fillers.count, reverse=True)[:5]
        flags.append(Flag(
            "R16", "low", 0.0,
            f"{len(fillers)} filler words ({', '.join(common)}).",
            f"Cut them: roughly {saved:.0f}s saved with no loss of meaning.",
            "O",
        ))
    lines = [b.vo for b in beats]
    for i, j, ratio in textutil.near_duplicates(lines, rules["redundancy"]["similarity"]):
        flags.append(Flag(
            "R17", "low", beats[j].start or 0.0,
            f"Beat {j + 1} repeats beat {i + 1} ({ratio:.0%} similar).",
            "Keep the stronger version.",
            rules["redundancy"]["evidence"],
        ))

    # ------------------------------------------------------------------ length
    if platform_max and duration > platform_max:
        flags.append(Flag(
            "R18", "high", duration,
            f"Duration {duration:.0f}s exceeds the platform maximum of {platform_max:.0f}s.",
            "Cut to fit, or choose another platform.",
            "V",
        ))

    # ------------------------------------------------------------------ timeline
    seconds = _timeline(beats, duration, last_payoff, rules)
    has_visual_notes = any(b.visual or b.cut or b.text for b in beats)
    limit = (
        visual_rules["max_static_seconds_long"]
        if duration > visual_rules["long_video_from"]
        else visual_rules["max_static_seconds_short"]
    )
    if has_visual_notes:
        run_start = None
        for sec in seconds:
            if sec.since_change > limit and run_start is None:
                run_start = sec.t - int(sec.since_change) + 1
            if sec.visual_change and run_start is not None:
                flags.append(Flag(
                    "R06", "medium", float(run_start),
                    f"No visual change from {run_start}s to {sec.t}s.",
                    "Add a cut, angle change, B-roll, zoom or on-screen text inside this stretch.",
                    visual_rules["evidence"],
                ))
                run_start = None
        if run_start is not None:
            flags.append(Flag(
                "R06", "medium", float(run_start),
                f"No visual change from {run_start}s to the end.",
                "Add a cut, angle change, B-roll, zoom or on-screen text inside this stretch.",
                visual_rules["evidence"],
            ))
    else:
        flags.append(Flag(
            "R06i", "info", 0.0,
            "No visual directions in the script, so visual pacing was not checked.",
            "Add VISUAL:/TEXT:/CUT notes to check visual pacing.",
            "H",
        ))

    loop_rules = rules["loops"]
    lo, hi = loop_rules["desert_window"]
    desert = 0
    desert_start = None
    for sec in seconds:
        in_window = lo * duration <= sec.t <= hi * duration
        if in_window and sec.open_loops == 0 and not sec.after_payoff:
            desert += 1
            desert_start = sec.t if desert_start is None else desert_start
        else:
            if desert >= loop_rules["desert_seconds"]:
                flags.append(Flag(
                    "R12", "medium", float(desert_start or 0),
                    f"{desert}s in the middle with no open question.",
                    "Add a micro-hook: tease the next point, raise a complication, or ask a question you answer later.",
                    loop_rules["evidence"],
                ))
            desert, desert_start = 0, None
    if desert >= loop_rules["desert_seconds"]:
        flags.append(Flag(
            "R12", "medium", float(desert_start or 0),
            f"{desert}s in the middle with no open question.",
            "Add a micro-hook: tease the next point, raise a complication, or ask a question you answer later.",
            loop_rules["evidence"],
        ))

    # ------------------------------------------------------------------ positives
    first_line = next((b.vo for b in beats if b.vo), "")
    last_line = next((b.vo for b in reversed(beats) if b.vo), "")
    overlap = set(textutil.keywords(first_line)) & set(textutil.keywords(last_line))
    if first_line and last_line and first_line != last_line and (overlap or last_line.rstrip().endswith(("...", "…"))):
        flags.append(Flag(
            "G01", "good", duration,
            "The ending echoes the opening, which can support a loop or a satisfying close.",
            "Check whether a seamless loop back to frame 1 works.",
            "O",
        ))
    if last_payoff is not None and any(b.pause and (b.end or 0) <= last_payoff + 0.01 and (b.end or 0) >= last_payoff - 1.5 for b in beats):
        flags.append(Flag("G02", "good", last_payoff, "A pause sets up the payoff.", "Keep it short.", "O"))

    flags.sort(key=lambda f: (SEVERITY_ORDER.get(f.severity, 9), f.time))
    total_words = sum(b.words for b in beats)
    speaking_time = sum(b.duration for b in beats if b.words)
    stats = {
        "beats": len(beats),
        "words": total_words,
        "words_per_second": total_words / speaking_time if speaking_time else 0.0,
        "visual_changes": sum(1 for b in beats if b.visual_change),
        "avg_seconds_between_changes": duration / max(1, sum(1 for b in beats if b.visual_change)),
        "loops_opened": sum(len(b.opens) for b in beats),
        "payoffs": len(payoff_times),
        "reading_ease": textutil.flesch_reading_ease(script.full_vo),
        "high_flags": sum(1 for f in flags if f.severity == "high"),
        "medium_flags": sum(1 for f in flags if f.severity == "medium"),
        "mean_risk": sum(s.risk for s in seconds) / max(1, len(seconds)),
    }
    report = RetentionReport(title, duration, script.timed, beats, seconds, flags, stats, hook)
    report.estimates = estimate_scores(report, platform_max)
    return report


def _timeline(beats: List[Beat], duration: float, last_payoff: Optional[float], rules: dict) -> List[Second]:
    n = max(1, int(math.ceil(duration)))
    seconds = [Second(t=t) for t in range(n)]
    weights = rules["risk_weights"]
    speech = rules["speech"]
    for beat in beats:
        start, end = beat.start or 0.0, beat.end or 0.0
        if beat.visual_change:
            idx = min(n - 1, int(start))
            seconds[idx].visual_change = True
        span = max(end - start, 0.001)
        for sec in seconds:
            overlap = max(0.0, min(end, sec.t + 1) - max(start, sec.t))
            if overlap > 0:
                sec.words += beat.words * overlap / span
                sec.beat = beat.index
                if beat.text:
                    sec.text_on_screen = True
    # open loops per second
    active: Dict[str, float] = {}
    events = []
    for beat in beats:
        for ident in beat.opens:
            events.append((beat.start or 0.0, "open", ident))
        for ident in beat.closes:
            events.append((beat.start or 0.0, "close", ident))
    events.sort(key=lambda e: (e[0], e[1] == "open"))
    for sec in seconds:
        for time, kind, ident in [e for e in events if sec.t <= e[0] < sec.t + 1]:
            if kind == "open":
                active[ident] = time
            else:
                active.pop(ident, None)
        sec.open_loops = len(active)
        sec.after_payoff = last_payoff is not None and sec.t > last_payoff + 1
    since = 0.0
    limit = rules["visual"]["max_static_seconds_short"]
    for sec in seconds:
        since = 0.0 if sec.visual_change else since + 1.0
        sec.since_change = since
        static = min(1.0, since / (2 * limit))
        rate = 0.0
        if sec.words:
            if sec.words > speech["fast_wps"]:
                rate = min(1.0, (sec.words - speech["fast_wps"]) / 2)
        no_loop = 0.0 if sec.open_loops else 1.0
        if sec.t < 3:
            no_loop *= 0.3  # the hook itself is the loop
        sec.risk = (
            weights["static"] * static
            + weights["no_loop"] * no_loop
            + weights["speech_rate"] * rate
            + weights["after_payoff"] * (1.0 if sec.after_payoff else 0.0)
        )
    return seconds


def estimate_scores(report: RetentionReport, platform_max: Optional[float] = None) -> Dict[str, dict]:
    """Heuristic suggestions for some scorecard criteria. Always marked as estimates."""
    sev = {"high": 0, "medium": 0, "low": 0}
    by_rule: Dict[str, int] = {}
    for f in report.flags:
        if f.severity in sev:
            sev[f.severity] += 1
        by_rule[f.rule] = by_rule.get(f.rule, 0) + 1

    def clamp(value: float) -> float:
        return round(max(1.0, min(10.0, value)), 1)

    hook_score = report.hook.get("score", 5.0)
    if "R01" in by_rule:
        hook_score -= 2
    if "R21" in by_rule:
        hook_score -= 0.5
    pacing = 8.5 - 1.2 * by_rule.get("R06", 0) - 0.8 * by_rule.get("R07", 0) - 0.5 * by_rule.get("R16", 0) \
        - 0.5 * by_rule.get("R17", 0) - 1.0 * by_rule.get("R19", 0) - 0.4 * by_rule.get("R07b", 0)
    ease = report.stats.get("reading_ease", 60.0)
    clarity = 5.0 + (ease - 50) / 10 - 0.5 * by_rule.get("R08", 0) - 0.5 * by_rule.get("R09", 0) \
        - 0.7 * by_rule.get("R10", 0)
    loops = report.stats.get("loops_opened", 0)
    curiosity = 4.0 + min(3.0, loops * 1.0) - 1.5 * by_rule.get("R12", 0) + (1.0 if report.hook.get("signals", {}).get("question") else 0)
    payoff = 7.0 - 3.0 * by_rule.get("R15", 0) - 1.5 * by_rule.get("R11", 0) - 1.5 * by_rule.get("R13", 0) \
        - 1.0 * by_rule.get("R14", 0)
    retention = 9.0 - 2.0 * sev["high"] - 0.8 * sev["medium"] - 0.2 * sev["low"]
    out = {
        "hook": {"score": clamp(hook_score), "why": "heuristic: opening-line signals and hook-window flags"},
        "pacing": {"score": clamp(pacing), "why": "heuristic: static stretches, speech rate, filler, setup"},
        "clarity": {"score": clamp(clarity), "why": f"heuristic: reading ease {ease:.0f}, long sentences, density"},
        "curiosity": {"score": clamp(curiosity), "why": f"heuristic: {loops} loops opened, mid-video deserts"},
        "payoff": {"score": clamp(payoff), "why": "heuristic: payoff present, all loops closed, placement"},
        "retention": {"score": clamp(retention), "why": f"heuristic: {sev['high']} high / {sev['medium']} medium flags"},
    }
    if platform_max:
        fits = report.duration <= platform_max
        out["platform_fit"] = {
            "score": 7.0 if fits else 2.0,
            "why": "heuristic: duration vs platform maximum only",
        }
    return out


# --------------------------------------------------------------------------- render

RISK_CHARS = " .:-=#"


def render_text(report: RetentionReport, show_beats: bool = True) -> str:
    lines = [
        f"RETENTION ANALYSIS: {report.title}",
        "=" * 72,
        f"Duration {report.duration:.1f}s ({'timed' if report.timed else 'timing estimated from word count'}) · "
        f"{report.stats.get('beats', 0)} beats · {report.stats.get('words', 0)} words · "
        f"{report.stats.get('words_per_second', 0):.1f} words/s",
        f"Visual changes: {report.stats.get('visual_changes', 0)} "
        f"(every {report.stats.get('avg_seconds_between_changes', 0):.1f}s) · loops opened: "
        f"{report.stats.get('loops_opened', 0)} · payoffs: {report.stats.get('payoffs', 0)} · "
        f"reading ease {report.stats.get('reading_ease', 0):.0f}",
        f"Opening line hook signals: {report.hook.get('score')}/10 — \"{report.hook.get('line', '')[:70]}\"",
        "",
        "Risk by second (blank = low, # = high):",
    ]
    if report.seconds:
        chars = "".join(
            RISK_CHARS[min(len(RISK_CHARS) - 1, int(s.risk * (len(RISK_CHARS) - 1) / 0.8))]
            for s in report.seconds
        )
        for offset in range(0, len(chars), 60):
            lines.append(f"  {offset:>4}s |{chars[offset:offset + 60]}|")
        loops = "".join(str(min(9, s.open_loops)) if s.open_loops else "·" for s in report.seconds)
        for offset in range(0, len(loops), 60):
            lines.append(f"  loops |{loops[offset:offset + 60]}|")
    lines.append("")
    lines.append("Flags:")
    for f in report.flags:
        lines.append(f"  [{f.severity.upper():<6}] {f.time:>5.1f}s {f.rule:<4} {f.message}")
        lines.append(f"                        → {f.fix}  [{f.evidence}]")
    if show_beats:
        lines.append("")
        lines.append("Beats:")
        for b in report.beats:
            content = b.vo or b.text or b.visual or ("(pause)" if b.pause else "")
            marks = "".join(
                [f" {{open:{i}}}" for i in b.opens] + [f" {{payoff:{i}}}" for i in b.payoffs]
            )
            lines.append(f"  {b.start or 0:>5.1f}-{b.end or 0:>5.1f}s {content[:58]}{marks}")
    lines.append("")
    lines.append("Heuristic flags, not predictions. Confirm against real retention graphs.")
    return "\n".join(lines)
