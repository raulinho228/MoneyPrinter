"""Analyse an existing video from its transcript (and optional metrics).

Input: an SRT/VTT/whisper-JSON transcript, a plain-text transcript, or a script file. Get a
transcript of your own video with whisper (``whisper video.mp4 --output_format srt``). Only
analyse videos you own or have permission to download; platform terms restrict downloading.

Output: hook classification, structure and pacing, what probably works (labelled as
hypotheses, never as proof of why it succeeded), weaknesses, and improved alternatives drafted
from the hook library. See templates/video-analysis.md.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Dict, List, Optional

from . import hooklib, retention, script, textutil
from .vocab import CATEGORIES

FAMILY_CUES: Dict[str, List[str]] = {
    "question": [r"\?\s*$", r"^(what|why|how|would|could|did|do|have|can|is|are|which|who) "],
    "contrarian": [r"\bstop\b", r"\bdon'?t\b", r"\bnever\b", r"\bwrong\b", r"\bmyth\b", r"\boverrated\b",
                   r"\blie\b", r"\beveryone (thinks|says)\b", r"\bunpopular opinion\b", r"\bisn'?t\b"],
    "results": [r"\bi went from\b", r"\bafter \d+ (days|weeks|months)\b", r"\bresult", r"\bbefore and after\b",
                r"\bhere'?s what happened\b", r"\bmade \$?\d", r"\blost \d", r"\bgained\b"],
    "educational": [r"\b\d+ (ways|tips|things|mistakes|steps|reasons|rules)\b", r"\bhow to\b", r"\bhere'?s how\b",
                    r"\bthe (easiest|fastest|best) way\b"],
    "story": [r"^(i|we) (was|were|had|got|found|met)\b", r"^when i\b", r"^last (week|year|night)\b",
              r"\bthis is the story\b", r"^so i\b", r"^my \w+ (told|said|asked)\b"],
    "challenge": [r"\bi tried\b", r"\bchallenge\b", r"\bfor (24|48) hours\b", r"^can (i|you)\b", r"\bbet\b",
                  r"\btested?\b"],
    "curiosity": [r"\bthe reason\b", r"\bsecret\b", r"\bnobody\b", r"\bwhat happens\b", r"\bhere'?s why\b",
                  r"\bturns out\b", r"\byou won'?t believe\b"],
    "authority": [r"^as an? \w+", r"\bi'?m an? (doctor|engineer|lawyer|teacher|nurse|chef|pilot)\b",
                  r"\b\d+ years (as|in)\b", r"\baccording to\b", r"\bstudy\b", r"\bdata\b"],
    "emotional": [r"^pov\b", r"^when you\b", r"\bif you'?ve ever\b", r"\bthat feeling\b", r"^me when\b"],
    "mystery": [r"\bsomething (strange|weird)\b", r"\bno one knows\b", r"\bdisappeared\b", r"\bunsolved\b",
                r"\bmystery\b"],
    "demonstration": [r"^watch\b", r"\blook at (this|what)\b", r"\bwatch this\b", r"^this is how\b"],
    "social": [r"^replying to\b", r"\byou asked\b", r"\bpart \d\b", r"\byou guys\b", r"\bcomment\b"],
    "humor": [r"^nobody:", r"^imagine\b", r"\blike a\b"],
}


def classify_hook(opening: str) -> List[dict]:
    lowered = opening.lower().strip()
    found = []
    for family, patterns in FAMILY_CUES.items():
        hits = [p for p in patterns if re.search(p, lowered)]
        if hits:
            found.append({"family": family, "cues": len(hits)})
    found.sort(key=lambda f: -f["cues"])
    return found


def detect_structure(parsed: script.Script) -> str:
    text = parsed.full_vo.lower()
    if re.search(r"\b(number|no\.?) ?(one|1|two|2|three|3)\b|\bfirst,.*second\b", text):
        return "list / countdown"
    if re.search(r"\bstep (one|1)\b|\bfirst,? (you|take|add)\b", text):
        return "tutorial"
    if re.search(r"\bmyth\b|\bactually\b.*\btrue\b|\beveryone thinks\b", text):
        return "myth–truth–proof"
    if re.search(r"\bvs\.?\b|\bversus\b|\bcompared to\b", text):
        return "versus / comparison"
    if re.search(r"^(i|we|when i|last)\b", parsed.beats[0].vo.lower() if parsed.beats and parsed.beats[0].vo else ""):
        return "personal story"
    if re.search(r"\bbut\b.*\bso\b|\bbut\b.*\btherefore\b", text):
        return "and–but–therefore"
    return "explainer (no clear framework detected)"


def ending_type(parsed: script.Script) -> str:
    last = next((b.vo for b in reversed(parsed.beats) if b.vo), "").lower()
    first = next((b.vo for b in parsed.beats if b.vo), "").lower()
    if textutil.cta_phrases(last):
        return "call to action"
    if textutil.stems(first) & textutil.stems(last) and first != last:
        return "callback / possible loop"
    if last.endswith("?"):
        return "question to the viewer"
    if textutil.has_payoff_cue(last):
        return "payoff line"
    return "abrupt or unclear"


def analyze_video(path: Path, category: Optional[str] = None, topic: str = "", n_alternatives: int = 5) -> dict:
    parsed = script.load(Path(path))
    if topic:
        parsed.meta["topic"] = topic
    report = retention.analyze(parsed)
    opening = report.hook.get("line", "")
    families = classify_hook(opening)
    strengths, weaknesses = [], []
    if not any(f.rule in ("R01", "R02", "R03") for f in report.flags):
        strengths.append("[H] The opening gets to the point quickly, with some hook signals.")
    if report.stats.get("loops_opened", 0) >= 2:
        strengths.append("[H] Several open questions or teasers carry attention forward.")
    if report.stats.get("payoffs", 0):
        strengths.append("[H] There is a clear answer or payoff line.")
    if any(f.rule == "G01" for f in report.flags):
        strengths.append("[H] The ending echoes the opening (loop or satisfying close).")
    if 2.3 <= report.stats.get("words_per_second", 0) <= 3.4:
        strengths.append("[H] Speaking pace is in a comfortable range.")
    for flag in report.flags:
        if flag.severity in ("high", "medium"):
            weaknesses.append(f"{flag.rule} at {flag.time:.1f}s: {flag.message}")

    alternatives = []
    used = {f["family"] for f in families}
    library = hooklib.load_hooks()
    pool = hooklib.search_hooks(library, category=category, max_risk="medium") if category in CATEGORIES else library
    seen_families = set()
    for hook in pool:
        if hook["family"] in used or hook["family"] in seen_families:
            continue
        seen_families.add(hook["family"])
        alternatives.append({
            "family": hook["family"],
            "structure": hooklib.fill(hook["structure"], {"TOPIC": topic or parsed.title, "SUBJECT": topic or parsed.title}),
            "model_example": hook["example"],
            "first_frame": hook["first_frame"],
        })
        if len(alternatives) >= n_alternatives:
            break

    return {
        "title": parsed.title,
        "source": str(path),
        "duration": round(report.duration, 1),
        "hook": {"opening_line": opening, "signal_score": report.hook.get("score"),
                 "families_detected": families or [{"family": "unclassified", "cues": 0}]},
        "structure": detect_structure(parsed),
        "ending": ending_type(parsed),
        "pacing": {
            "words_per_second": round(report.stats.get("words_per_second", 0), 2),
            "reading_ease": round(report.stats.get("reading_ease", 0)),
            "loops_opened": report.stats.get("loops_opened", 0),
            "payoffs": report.stats.get("payoffs", 0),
        },
        "what_probably_works": strengths or ["[H] Nothing stands out from the transcript alone; check visuals and metrics."],
        "weaknesses": weaknesses,
        "flags": [f.to_dict() for f in report.flags],
        "improved_hook_alternatives": alternatives,
        "score_estimates": report.estimates,
        "caveat": "Transcript-only analysis cannot see visuals, editing or audience. Views do not prove why a video "
                  "worked: treat 'what probably works' as hypotheses and check them against metrics.",
    }


def render_text(result: dict) -> str:
    lines = [f"VIDEO ANALYSIS: {result['title']} ({result['duration']}s)", "=" * 72]
    hook = result["hook"]
    fams = ", ".join(f"{f['family']}" for f in hook["families_detected"])
    lines += [f"Hook: \"{hook['opening_line'][:80]}\"", f"  families: {fams} · signal score {hook['signal_score']}/10",
              f"Structure: {result['structure']} · Ending: {result['ending']}",
              f"Pacing: {result['pacing']['words_per_second']} words/s · reading ease {result['pacing']['reading_ease']} · "
              f"loops {result['pacing']['loops_opened']} · payoffs {result['pacing']['payoffs']}", "",
              "What probably works:"]
    lines += [f"  + {s}" for s in result["what_probably_works"]]
    lines.append("Weaknesses:")
    lines += [f"  - {w}" for w in result["weaknesses"]] or ["  (none flagged)"]
    lines.append("Improved hook alternatives (from other families):")
    for alt in result["improved_hook_alternatives"]:
        lines.append(f"  * [{alt['family']}] {alt['structure']}")
        lines.append(f"      e.g. “{alt['model_example']}”")
    lines.append("")
    lines.append(result["caveat"])
    return "\n".join(lines)
