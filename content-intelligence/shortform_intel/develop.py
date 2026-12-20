"""Idea → production package (Phase 15).

``develop`` walks the 15 steps of frameworks/production-pipeline.md:

 1 audience            6 structure (framework + beat timing)   11 platform versions
 2 research checklist  7 script (skeleton, or LLM draft)        12 titles, captions, hashtags
 3 angles              8 scene-by-scene breakdown               13 evaluation (scorecard)
 4 concepts            9 editing recommendations                14 weaknesses
 5 hooks (compared)   10 retention plan / analysis              15 improvements before delivery

Offline (default) it produces a complete workbook: every decision the knowledge base can make
is made, and every creative slot is marked ``[WRITE: ...]`` with its word budget. With
``llm="ollama"`` it asks a local Ollama model to write the script, runs the retention analyser
and the scorer on it, and does one revision pass against the flags. ``prompt_pack`` returns a
self-contained prompt for any other LLM (e.g. Claude) that encodes the same rules.
"""

from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.request
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Sequence

from . import DATA_DIR, hooklib, platforms, retention, scoring, script, textutil
from .vocab import CATEGORIES, HOOK_FAMILIES, PLATFORMS

PRACTICAL_WPS = 2.6 * 0.85  # planning words/second after room for pauses (storytelling-frameworks.md)


def _load(name: str) -> dict:
    return json.loads((DATA_DIR / name).read_text(encoding="utf-8"))


@dataclass
class Brief:
    idea: str
    category: str = "education"
    audience: str = "curious general viewers"
    platforms: List[str] = field(default_factory=lambda: ["tiktok", "youtube-shorts", "instagram-reels"])
    length_s: Optional[int] = None
    objective: Optional[str] = None
    notes: str = ""

    def validate(self) -> None:
        if not self.idea.strip():
            raise ValueError("the idea is empty")
        if self.category not in CATEGORIES:
            raise ValueError(f"unknown category '{self.category}' (choose from: {', '.join(CATEGORIES)})")
        for p in self.platforms:
            if p not in PLATFORMS:
                raise ValueError(f"unknown platform '{p}' (choose from: {', '.join(PLATFORMS)})")


# --------------------------------------------------------------------------- steps 1-6


def audience_profile(brief: Brief, defaults: dict) -> dict:
    return {
        "who": brief.audience,
        "questions_to_answer": [
            f"What does {brief.audience} already believe or know about {brief.idea}?",
            "What do they want from it: to learn, to laugh, to feel something, to decide, to belong?",
            "Which words do they use for it? (Check comments, search suggestions, forums.)",
            "What would make them send it to someone? Who would they send it to?",
            "What would make them scroll away in the first second?",
        ],
        "category_motivation": f"Default objective for {brief.category}: {defaults['objective']} "
                               "(see databases/category-playbooks.md).",
        "method": "research/audience-research.md",
    }


def research_checklist(brief: Brief, defaults: dict) -> List[str]:
    items = [
        f"List every factual claim the video will make about '{brief.idea}' and find a primary source for each.",
        "Mark any number, date or quote you cannot source: cut it or say it is uncertain.",
        "Search the topic on each target platform: note the top 5 videos, their hooks and what they miss "
        "(templates/competitor-analysis.md).",
        "Find the one detail competitors leave out: that is your angle (frameworks/content-research.md).",
        "Collect the visuals you need (own footage first; licensed stock; archive with rights).",
    ]
    items += [f"Category risk: {risk}" for risk in defaults.get("risks", [])]
    return items


def select_angles(brief: Brief, n: int = 6) -> List[dict]:
    data = _load("angles.json")["angles"]
    goals = _load("frameworks.json")["goal_aliases"].get(brief.objective or "balanced", [])
    scored = []
    for angle in data:
        fit = 0.0
        fit += 2.0 if brief.category in angle["categories"] else 0.0
        fit += 1.0 * len(set(goals) & set(angle["goals"]))
        scored.append((fit, angle))
    scored.sort(key=lambda item: item[0], reverse=True)
    out = []
    for fit, angle in scored[:n]:
        pitch = angle["pitch"].format(topic=_inline(brief.idea), audience=brief.audience)
        pitch = pitch[0].upper() + pitch[1:]
        out.append({**angle, "pitch": pitch, "fit": fit})
    return out


def _inline(text: str) -> str:
    """Lower-case the first letter so an idea reads naturally mid-sentence ('why bridges hum')."""
    text = text.strip().rstrip(".?!")
    if len(text) > 1 and text[0].isupper() and not text[1].isupper():
        return text[0].lower() + text[1:]
    return text


def select_framework(brief: Brief, angle: dict, defaults: dict, length: int) -> dict:
    frameworks = {f["id"]: f for f in _load("frameworks.json")["frameworks"]}
    candidates = [f for f in angle["frameworks"] if f in frameworks]
    candidates += [f for f in defaults["frameworks"] if f in frameworks and f not in candidates]
    for fid in candidates:
        fw = frameworks[fid]
        if min(fw["lengths"]) <= length <= max(fw["lengths"]) + 15:
            return fw
    return frameworks["hook-escalation-payoff"]


def concepts(brief: Brief, angles: Sequence[dict], defaults: dict, length: int) -> List[dict]:
    formats = defaults.get("formats", ["talking head"])
    out = []
    for i, angle in enumerate(angles[:3]):
        fw = select_framework(brief, angle, defaults, length)
        out.append({
            "name": f"Concept {chr(65 + i)}: {angle['name']}",
            "angle": angle["id"],
            "premise": angle["pitch"],
            "format": formats[i % len(formats)],
            "framework": fw["name"],
            "framework_id": fw["id"],
            "hook_families": angle["families"],
            "payoff": "[WRITE: the specific answer/result the viewer gets — decide this before the hook]",
            "why_it_could_work": "[H] fits the category's default objective and hook families; "
                                 "check against the audience questions in step 1.",
            "risk": "Weak if the payoff is not genuinely surprising or useful for this audience.",
        })
    return out


SLOT_TOPIC = {"TOPIC", "SUBJECT", "THE SUBJECT", "THING", "THE THING", "TOPIC OR THING"}
SLOT_AUDIENCE = {"AUDIENCE", "WHO", "VIEWER", "GROUP", "TARGET VIEWER"}


def draft_hooks(brief: Brief, defaults: dict, angles: Sequence[dict], n: int = 12, max_risk: str = "medium") -> List[dict]:
    library = hooklib.load_hooks()
    preferred = list(dict.fromkeys(list(defaults["hook_families"]) + [f for a in angles for f in a["families"]]))
    band = _length_band(brief.length_s or defaults["length_s"])
    allowed = hooklib.ETHICS_LEVELS[: hooklib.ETHICS_LEVELS.index(max_risk) + 1]
    scored = []
    for hook in library:
        if hook["ethics_risk"] not in allowed:
            continue
        fit = 0.0
        if brief.category in hook["categories"]:
            fit += 3.0
        if hook["family"] in preferred:
            fit += 2.0 - 0.15 * preferred.index(hook["family"])
        if band in hook["best_lengths"]:
            fit += 1.0
        fit += {"S": 1.0, "M": 0.7, "V": 0.7}.get(hook["evidence"], 0.0)
        fit += 0.2 * len(hook["mechanisms"])
        scored.append((fit, hook))
    scored.sort(key=lambda item: (-item[0], item[1]["id"]))
    picked: List[dict] = []
    per_family: Dict[str, int] = {}
    for fit, hook in scored:
        if per_family.get(hook["family"], 0) >= 2:
            continue
        per_family[hook["family"]] = per_family.get(hook["family"], 0) + 1
        values = {s: brief.idea for s in SLOT_TOPIC} | {s: brief.audience for s in SLOT_AUDIENCE}
        draft = hooklib.fill(hook["structure"], values)
        picked.append({
            "id": hook["id"],
            "name": hook["name"],
            "family": hook["family"],
            "fit": round(fit, 2),
            "draft": draft,
            "open_slots": [s for s in hooklib.slots(draft)],
            "model_example": hook["example"],
            "first_frame": hook["first_frame"],
            "payoff_requirement": hook["payoff_requirement"],
            "ethics_risk": hook["ethics_risk"],
            "evidence": hook["evidence"],
        })
        if len(picked) >= n:
            break
    return picked


def _length_band(length: int) -> str:
    if length < 15:
        return "under-15s"
    if length <= 30:
        return "15-30s"
    if length <= 60:
        return "30-60s"
    if length <= 90:
        return "60-90s"
    return "90-180s"


def beat_plan(framework: dict, length: int, wps: float = PRACTICAL_WPS) -> List[dict]:
    plan = []
    cursor = 0.0
    for beat in framework["beats"]:
        seconds = beat["share"] * length
        plan.append({
            "beat": beat["name"],
            "start": round(cursor, 1),
            "end": round(cursor + seconds, 1),
            "seconds": round(seconds, 1),
            "word_budget": max(3, int(seconds * wps)),
            "purpose": beat["purpose"],
            "write": beat["write"],
        })
        cursor += seconds
    return plan


# --------------------------------------------------------------------------- steps 7-12


def _ts(seconds: float) -> str:
    return f"{int(seconds // 60)}:{int(round(seconds % 60)):02d}"


def script_skeleton(brief: Brief, plan: Sequence[dict], hook: dict, change_every: float) -> str:
    lines = [
        f"TITLE: {brief.idea}",
        f"TOPIC: {brief.idea}",
        f"PLATFORM: {brief.platforms[0]}",
        f"CATEGORY: {brief.category}",
        "---",
    ]
    for i, beat in enumerate(plan):
        lines.append(f"## {beat['beat']}")
        marker = ""
        if i == 0:
            marker = " {open:main}"
        elif beat["beat"] in ("payoff", "result", "reveal", "verdict", "therefore", "solve", "proof", "punch", "item-1", "resolution", "climax"):
            marker = " {payoff:main}"
        shots = max(1, int(round(beat["seconds"] / change_every)))
        for shot in range(shots):
            start = beat["start"] + shot * beat["seconds"] / shots
            budget = max(2, beat["word_budget"] // shots)
            if i == 0 and shot == 0:
                vo = f"[WRITE from hook draft: {hook['draft']} — ≤ {min(12, budget)} words]"
                model = hook["first_frame"]
                model = model if len(model) <= 90 else model[:87].rsplit(" ", 1)[0] + "..."
                visual = f"[FIRST FRAME: the most striking image of {_inline(brief.idea)} (model from {hook.get('id', 'library')}: {model})]"
                text = "[TEXT: hook in ≤ 6 words]"
            else:
                vo = f"[WRITE: {beat['write']} — ≤ {budget} words]"
                visual = "[VISUAL: show what the line says]"
                text = "[TEXT: key word]" if shot == 0 else ""
            cut = "CUT | " if shot > 0 or i > 0 else ""
            segs = [s for s in (f"VISUAL: {visual}", f"TEXT: {text}" if text else "", f"VO: {vo}") if s]
            lines.append(f"[{_ts(start)}] {cut}{' | '.join(segs)}{marker if shot == 0 else ''}")
    return "\n".join(lines) + "\n"


def scene_breakdown(plan: Sequence[dict], defaults: dict) -> List[dict]:
    rows = []
    for beat in plan:
        rows.append({
            "time": f"{_ts(beat['start'])}–{_ts(beat['end'])}",
            "beat": beat["beat"],
            "vo": f"{beat['write']} (≤ {beat['word_budget']} words)",
            "on_screen_text": "Hook in ≤ 6 words" if beat["start"] == 0 else "Key word or number only",
            "visual": "Most striking image first" if beat["start"] == 0 else "Show what is said; new shot every "
                      f"~{defaults['change_every_s']} s",
            "camera": "Close, eye-level, subject centred in safe zone",
            "edit": "Cut on the first word; no intro" if beat["start"] == 0 else "Cut on action or on the 'but'",
            "audio": "Voice clear and dry; music low" if beat["start"] == 0 else "Duck music under VO; SFX only on reveals",
        })
    return rows


def editing_notes(brief: Brief, defaults: dict, length: int) -> List[str]:
    return [
        f"Visual change (cut, angle, B-roll, zoom or text) roughly every {defaults['change_every_s']} s [O]; "
        "vary it on purpose and hold still before the reveal.",
        "Burned-in captions, 2–4 words at a time, high contrast, inside the safe zone; highlight one key word "
        "(research/editing.md).",
        "On-screen text must be readable at ~15 characters per second (data/retention_rules.json).",
        "Duck music under speech; use one sound effect to mark the payoff.",
        "No logo intro, no fade from black, no 'hey guys'.",
        "Export a clean 9:16 master per platform; no other app's watermark.",
        f"Formats that suit {brief.category}: {', '.join(defaults.get('formats', []))}.",
        "Technique catalogue: databases/editing-techniques.md.",
    ]


def retention_plan(plan: Sequence[dict], length: int) -> List[str]:
    payoff = next((b for b in plan if b["beat"] in ("payoff", "result", "reveal", "verdict", "therefore", "solve",
                                                    "proof", "punch", "item-1", "resolution", "climax")), plan[-1])
    notes = [
        "0–1 s: frame 1, first spoken words and on-screen text all state the same promise.",
        "By 3 s: the viewer knows the topic and why it matters to them.",
        f"Open the main loop in the hook; pay it off at ~{_ts(payoff['start'])} (not earlier than ~60% of runtime "
        "unless the format is a list).",
    ]
    spacing = 6 if length <= 45 else 10
    marks = [t for t in range(spacing, int(payoff["start"]), spacing)]
    if marks:
        notes.append("Micro-hooks (tease, complication or question) near: " + ", ".join(_ts(m) for m in marks))
    notes.append("End within ~2 s of the payoff; make the last line lead back into the first frame if it fits.")
    notes.append("Run `python -m shortform_intel retention script.txt` after writing and fix high/medium flags.")
    return notes


def platform_versions(brief: Brief, length: int) -> Dict[str, dict]:
    package = {"duration_s": length, "aspect": "9:16", "width": 1080, "height": 1920}
    plan = platforms.adaptation_plan(package, brief.platforms)
    return plan


def titles_and_captions(brief: Brief) -> dict:
    topic = brief.idea.rstrip(".?!")
    return {
        "title_formulas": [
            f"[Specific claim about {topic}] (≤ 60 characters reads best on the Shorts shelf [O])",
            f"Why [surprising detail] — {topic}",
            f"[Number] [things/steps] for {topic} — only if the video is a list",
        ],
        "caption_formula": "Line 1 restates the hook in searchable words; line 2 adds context or a genuine question; "
                           "then 3–5 relevant hashtags (Instagram allows at most 5).",
        "keywords": textutil.keywords(brief.idea)[:6],
        "hashtags": "3–5 specific tags: 1 topic tag, 1–2 niche tags, 1 format/series tag. No unrelated trending tags.",
        "cta": _load("categories.json")["categories"][brief.category]["cta"],
        "rules": "Captions and titles must not promise more than the video delivers (research/copywriting.md).",
    }


# --------------------------------------------------------------------------- LLM


def ollama_generate(prompt: str, model: Optional[str] = None, base_url: Optional[str] = None, timeout: float = 180) -> str:
    """Call a local Ollama server (same env vars as MoneyPrinter)."""
    base = (base_url or os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")).rstrip("/")
    model = model or os.getenv("OLLAMA_MODEL", "llama3.1:8b")
    payload = json.dumps({"model": model, "prompt": prompt, "stream": False}).encode("utf-8")
    request = urllib.request.Request(f"{base}/api/generate", data=payload, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8")).get("response", "")
    except (urllib.error.URLError, TimeoutError) as err:
        raise RuntimeError(f"Ollama request failed at {base}: {err}") from err


SCRIPT_RULES = """Rules (from the content-intelligence knowledge base):
- No greeting, no "in this video", no intro. The first line is the hook: specific, under 12 words.
- Frame 1, the first spoken line and the on-screen text say the same thing.
- Every beat follows from the last with "but" or "therefore", never "and then".
- Open one main question in the hook and answer it clearly at the payoff beat; answer every question you raise.
- One idea. Plain spoken words, short sentences (under 20 words). No filler ("basically", "actually", "literally").
- Never invent statistics, studies, quotes or dates. If a fact needs checking, write it and add [VERIFY] after it.
- End within one or two lines of the payoff. No "like and subscribe" before the payoff.
- Write like a person talking to one viewer, not like an AI: no "delve", "unlock", "game-changer", "in today's world"."""

SCRIPT_FORMAT = """Output format: one line per shot, exactly like this, nothing else:
[0:00] VISUAL: <what we see> | TEXT: <on-screen text, ≤ 6 words> | VO: <spoken words> {open:main}
[0:03] CUT | VISUAL: <...> | VO: <...>
...
[0:24] VISUAL: <...> | TEXT: <...> | VO: <the answer> {payoff:main}
Put {open:main} on the hook line and {payoff:main} on the line that answers it."""


def prompt_pack(brief: Brief, package: dict) -> str:
    fw = package["structure"]
    beats = "\n".join(
        f"- {b['beat']} ({b['start']}–{b['end']} s, ≤ {b['word_budget']} words): {b['purpose']} Write: {b['write']}"
        for b in fw["beats"]
    )
    hooks = "\n".join(f"- {h['draft']}  (model: {h['model_example']})" for h in package["hooks"][:6])
    return f"""You are writing a short-form video script.

Idea: {brief.idea}
Audience: {brief.audience}
Category: {brief.category} · Objective: {package['brief']['objective']} · Length: {package['brief']['length_s']} s
Platforms: {', '.join(brief.platforms)}
Angle: {package['chosen_concept']['premise']}
Framework: {fw['name']}
Beats:
{beats}

Hook structures to choose from (fill the [SLOTS] with real specifics, or write a better one in the same spirit):
{hooks}

{SCRIPT_RULES}

{SCRIPT_FORMAT}
"""


def _clean_llm_script(text: str) -> str:
    lines = [l.strip() for l in text.splitlines()]
    kept = [l for l in lines if re.match(r"^\[\d+:\d{2}", l) or l.startswith("## ") or l.startswith("(pause")]
    return "\n".join(kept)


# --------------------------------------------------------------------------- pipeline


def develop(brief: Brief, llm: Optional[str] = None, model: Optional[str] = None, revise: bool = True) -> dict:
    brief.validate()
    cats = _load("categories.json")["categories"]
    defaults = cats[brief.category]
    objective = brief.objective or defaults["objective"]
    length = int(brief.length_s or defaults["length_s"])
    brief.objective, brief.length_s = objective, length

    angles = select_angles(brief)
    concept_list = concepts(brief, angles, defaults, length)
    chosen = concept_list[0]
    fw = select_framework(brief, angles[0], defaults, length)
    plan = beat_plan(fw, length)
    hooks = draft_hooks(brief, defaults, angles)
    top_hook = hooks[0] if hooks else {"draft": brief.idea, "first_frame": "[the most striking image]"}
    skeleton = script_skeleton(brief, plan, top_hook, defaults["change_every_s"])

    package: dict = {
        "brief": asdict(brief),
        "audience": audience_profile(brief, defaults),
        "research_checklist": research_checklist(brief, defaults),
        "angles": angles,
        "concepts": concept_list,
        "chosen_concept": chosen,
        "hooks": hooks,
        "structure": {"framework_id": fw["id"], "name": fw["name"], "stf": fw.get("stf"), "beats": plan},
        "script": skeleton,
        "script_status": "skeleton: fill every [WRITE] slot, then run the retention analyser",
        "scenes": scene_breakdown(plan, defaults),
        "editing": editing_notes(brief, defaults, length),
        "retention_plan": retention_plan(plan, length),
        "platform_versions": platform_versions(brief, length),
        "titles_captions": titles_and_captions(brief),
    }

    if llm == "ollama":
        draft = _clean_llm_script(ollama_generate(prompt_pack(brief, package), model=model))
        if draft:
            parsed = script.parse_script(f"TITLE: {brief.idea}\nTOPIC: {brief.idea}\n---\n" + draft)
            report = retention.analyze(parsed)
            if revise and any(f.severity in ("high", "medium") for f in report.flags):
                fixes = "\n".join(f"- {f.message} Fix: {f.fix}" for f in report.flags if f.severity in ("high", "medium"))
                revised = _clean_llm_script(ollama_generate(
                    prompt_pack(brief, package) + f"\nHere is a draft:\n{draft}\n\nRevise it to fix these problems:\n{fixes}\n",
                    model=model,
                ))
                if revised:
                    draft = revised
            package["script"] = f"TITLE: {brief.idea}\nTOPIC: {brief.idea}\nPLATFORM: {brief.platforms[0]}\n---\n{draft}\n"
            package["script_status"] = "LLM draft (review every [VERIFY] and every fact before production)"

    parsed = script.parse_script(package["script"])
    has_placeholders = "[WRITE" in package["script"]
    report = retention.analyze(parsed)
    if not has_placeholders:
        package["retention"] = {
            "flags": [f.to_dict() for f in report.flags],
            "stats": report.to_dict()["stats"],
        }
        card = {"title": brief.idea, "objective": objective, "scores": {}}
        result = scoring.score(card, estimates=report.estimates, objective=objective)
        package["evaluation"] = result.to_dict()
    else:
        package["evaluation"] = {
            "status": "Score after the script is written: fill templates/scorecard (or scorecard.json) and run "
                      "`python -m shortform_intel score scorecard.json`.",
            "criteria": [c["id"] for c in scoring.load_model()["criteria"]],
        }
    package["weaknesses"] = _weaknesses(package)
    package["improvements"] = _improvements(package)
    package["pre_delivery_checklist"] = PRE_DELIVERY
    return package


PRE_DELIVERY = [
    "Every factual claim has a source; every [VERIFY] is resolved.",
    "The hook's promise is delivered, and no question is left unanswered.",
    "First frame works as a still at thumbnail size.",
    "Captions are accurate, readable and inside the safe zone.",
    "No watermark from another app; clean master per platform.",
    "AI-generated or altered realistic content is labelled where the platform requires it.",
    "Music is licensed for the account type and the video length.",
    "Score ≥ 7.5 with no critical criterion below 5 (frameworks/video-scoring.md).",
]


def _weaknesses(package: dict) -> List[str]:
    out = []
    evaluation = package.get("evaluation", {})
    for flag in evaluation.get("red_flags", []):
        out.append(f"Score: {flag}")
    for flag in package.get("retention", {}).get("flags", []):
        if flag["severity"] in ("high", "medium"):
            out.append(f"Retention {flag['rule']} at {flag['time']}s: {flag['message']}")
    if not out:
        if "[WRITE" in package["script"]:
            out.append("Script not written yet: weaknesses are assessed after drafting.")
        out.append("The chosen concept's payoff is not defined yet: decide it before writing the hook.")
    return out


def _improvements(package: dict) -> List[str]:
    out = []
    for imp in package.get("evaluation", {}).get("top_improvements", []):
        out.append(f"{imp['name']}: {imp['actions'][0]}")
    for flag in package.get("retention", {}).get("flags", [])[:5]:
        if flag["severity"] in ("high", "medium"):
            out.append(flag["fix"])
    if not out:
        out = [
            "Write three versions of the hook from different families and keep the most specific.",
            "Read the script aloud with a timer; cut until it fits the beat word budgets.",
            "Ask: what is the one thing a viewer would repeat to a friend? Make sure it is on screen.",
        ]
    return list(dict.fromkeys(out))


# --------------------------------------------------------------------------- render


def render_markdown(package: dict) -> str:
    b = package["brief"]
    md = [
        f"# Production package: {b['idea']}",
        f"> Generated by `shortform_intel develop` · category **{b['category']}** · objective **{b['objective']}** · "
        f"length **{b['length_s']} s** · platforms {', '.join(b['platforms'])}",
        "",
        "## 1. Audience",
        f"**Who:** {package['audience']['who']}  ",
        package["audience"]["category_motivation"],
        "",
    ]
    md += [f"- {q}" for q in package["audience"]["questions_to_answer"]]
    md += ["", "## 2. Research checklist", ""] + [f"- [ ] {item}" for item in package["research_checklist"]]
    md += ["", "## 3. Angles", "", "| Angle | Pitch | Fit [H] |", "|---|---|---|"]
    md += [f"| {a['name']} | {a['pitch']} | {a['fit']:g} |" for a in package["angles"]]
    md += ["", "## 4. Concepts", ""]
    for c in package["concepts"]:
        md += [f"### {c['name']}", f"- **Premise:** {c['premise']}", f"- **Format:** {c['format']} · "
               f"**Framework:** {c['framework']}", f"- **Payoff:** {c['payoff']}", f"- **Risk:** {c['risk']}", ""]
    md += [f"**Chosen:** {package['chosen_concept']['name']}", "", "## 5. Hooks (compare, then test the best two)", "",
           "| # | Structure (filled) | Family | Fit | Evidence | Risk |", "|---|---|---|---|---|---|"]
    for i, h in enumerate(package["hooks"], 1):
        md.append(f"| {i} | {h['draft']} | {h['family']} | {h['fit']} | [{h['evidence']}] | {h['ethics_risk']} |")
    md += ["", "Model examples and payoff requirements:", ""]
    md += [f"- **{h['name']}** ({h['id']}): e.g. “{h['model_example']}” — payoff: {h['payoff_requirement']}"
           for h in package["hooks"][:5]]
    s = package["structure"]
    md += ["", f"## 6. Structure: {s['name']} ({s.get('stf', '')})", "",
           "| Beat | Time (s) | Words | Purpose |", "|---|---|---|---|"]
    md += [f"| {x['beat']} | {x['start']}–{x['end']} | ≤ {x['word_budget']} | {x['purpose']} |" for x in s["beats"]]
    md += ["", f"## 7. Script ({package['script_status']})", "", "```text", package["script"].rstrip(), "```", "",
           "## 8. Scene-by-scene breakdown", "", "| Time | Beat | VO | Text | Visual | Camera | Edit | Audio |",
           "|---|---|---|---|---|---|---|---|"]
    md += [f"| {r['time']} | {r['beat']} | {r['vo']} | {r['on_screen_text']} | {r['visual']} | {r['camera']} | "
           f"{r['edit']} | {r['audio']} |" for r in package["scenes"]]
    md += ["", "## 9. Editing", ""] + [f"- {e}" for e in package["editing"]]
    md += ["", "## 10. Retention plan", ""] + [f"- {r}" for r in package["retention_plan"]]
    if package.get("retention"):
        md += ["", "Analyser flags on this script:", ""]
        md += [f"- [{f['severity']}] {f['time']}s {f['message']} → {f['fix']}" for f in package["retention"]["flags"]]
    md += ["", "## 11. Platform versions", ""]
    for key, entry in package["platform_versions"].items():
        md.append(f"### {entry['name']}")
        md += [f"- {c['status'].upper()}: {c['message']}" for c in entry["checks"]]
        md += [f"- Adapt: {a}" for a in entry["adapt"]]
        md.append("")
    t = package["titles_captions"]
    md += ["## 12. Titles, captions, hashtags", ""] + [f"- Title: {x}" for x in t["title_formulas"]]
    md += [f"- Caption: {t['caption_formula']}", f"- Keywords: {', '.join(t['keywords'])}",
           f"- Hashtags: {t['hashtags']}", f"- CTA: {t['cta']}", f"- {t['rules']}", "", "## 13. Evaluation", ""]
    ev = package["evaluation"]
    if "overall" in ev:
        md.append(f"**Estimated overall: {ev['overall']} / 10 — {ev['band']}** (heuristic estimates only; "
                  "score the full card by judgment before production)")
        md += [f"- {c['name']}: {c['score']} — {c['why']}" for c in ev["criteria"]]
    else:
        md.append(ev["status"])
    md += ["", "## 14. Weaknesses", ""] + [f"- {w}" for w in package["weaknesses"]]
    md += ["", "## 15. Improvements before delivery", ""] + [f"- {i}" for i in package["improvements"]]
    md += ["", "### Pre-delivery checklist", ""] + [f"- [ ] {c}" for c in package["pre_delivery_checklist"]]
    md += ["", "_A score or a checklist does not guarantee views. Test, measure, and log the result in "
           "experiments/experiments.md._"]
    return "\n".join(md) + "\n"


def export_moneyprinter(script_text: str, subject: str, voice: str = "en_us_001", ai_model: str = "") -> dict:
    """Build a MoneyPrinter /api/generate payload that narrates this script's voiceover verbatim.

    MoneyPrinter sends ``customPrompt`` to its LLM as the script prompt, so the prompt asks the
    model to return the text unchanged. Only the voiceover carries over: MoneyPrinter chooses
    its own stock footage and captions.
    """
    parsed = script.parse_script(script_text)
    vo = " ".join(b.vo for b in parsed.beats if b.vo).strip()
    if not vo or "[WRITE" in vo:
        raise ValueError("the script has no finished voiceover to export")
    prompt = (
        "Return the following script exactly as written, word for word, as plain text. "
        "Do not add, remove or change anything. Do not add a title, quotes or formatting.\n\n" + vo + "\n\n"
    )
    payload = {
        "videoSubject": subject,
        "voice": voice,
        "paragraphNumber": 1,
        "customPrompt": prompt,
        "useMusic": False,
        "automateYoutubeUpload": False,
    }
    if ai_model:
        payload["aiModel"] = ai_model
    return payload
