"""Video quality scoring (Phase 13).

Scores a concept or script on 15 criteria (1-10), blends a weighted arithmetic
mean with a weighted geometric mean, then caps the result so that a strong
criterion can never hide a serious weakness. See frameworks/video-scoring.md.

Scorecard input (JSON)::

    {
      "title": "Why bridges hum",
      "objective": "education",            # optional profile: see data/scoring.json
      "scores": {
        "hook": {"score": 7, "why": "Specific question, picture agrees"},
        "clarity": 8,
        ...
      }
    }

A plain-text scorecard is also accepted, one criterion per line::

    hook: 7  # specific question, picture agrees
"""

from __future__ import annotations

import json
import math
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Sequence

from . import DATA_DIR

SCORING_FILE = DATA_DIR / "scoring.json"


def load_model(path: Path = SCORING_FILE) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


@dataclass
class CriterionResult:
    id: str
    name: str
    score: float
    weight: float
    critical: bool
    why: str = ""
    estimated: bool = False


@dataclass
class ScoreResult:
    title: str
    objective: str
    criteria: List[CriterionResult]
    arithmetic: float
    geometric: float
    blended: float
    overall: float
    caps: List[str]
    red_flags: List[str]
    gates: List[str]
    band: str
    improvements: List[dict] = field(default_factory=list)
    missing: List[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "objective": self.objective,
            "overall": round(self.overall, 2),
            "band": self.band,
            "arithmetic_mean": round(self.arithmetic, 2),
            "geometric_mean": round(self.geometric, 2),
            "blended": round(self.blended, 2),
            "caps_applied": self.caps,
            "red_flags": self.red_flags,
            "gates": self.gates,
            "missing": self.missing,
            "criteria": [
                {
                    "id": c.id,
                    "name": c.name,
                    "score": c.score,
                    "weight": round(c.weight, 2),
                    "critical": c.critical,
                    "why": c.why,
                    "estimated": c.estimated,
                }
                for c in self.criteria
            ],
            "top_improvements": self.improvements,
        }


def parse_scorecard_text(text: str) -> dict:
    """Parse ``criterion: score  # why`` lines (and optional ``title:``/``objective:``)."""
    card: dict = {"scores": {}}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("//"):
            continue
        match = re.match(r"^([A-Za-z_ -]+):\s*(.*)$", line)
        if not match:
            continue
        key = match.group(1).strip().lower().replace(" ", "_").replace("-", "_")
        rest = match.group(2)
        if key in ("title", "objective"):
            card[key] = rest.strip()
            continue
        why = ""
        if "#" in rest:
            rest, why = rest.split("#", 1)
        number = re.search(r"\d+(\.\d+)?", rest)
        if number:
            card["scores"][key] = {"score": float(number.group(0)), "why": why.strip()}
    return card


def load_scorecard(path: Path) -> dict:
    text = Path(path).read_text(encoding="utf-8")
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return parse_scorecard_text(text)
    if not isinstance(data, dict):
        raise ValueError(f"{path}: scorecard must be a JSON object")
    return data


def _weights(model: dict, objective: str) -> Dict[str, float]:
    profiles = model.get("profiles", {})
    if objective not in profiles or objective.startswith("_"):
        known = ", ".join(k for k in profiles if not k.startswith("_"))
        raise ValueError(f"unknown objective '{objective}' (known: {known})")
    multipliers = profiles[objective]
    raw = {c["id"]: c["weight"] * float(multipliers.get(c["id"], 1.0)) for c in model["criteria"]}
    total = sum(raw.values())
    return {key: value * 100.0 / total for key, value in raw.items()}


def _has_score(entry) -> bool:
    value = entry.get("score") if isinstance(entry, dict) else entry
    return value is not None and str(value).strip() != ""


def _coerce(entry) -> tuple:
    if isinstance(entry, dict):
        return float(entry.get("score")), str(entry.get("why", "")), bool(entry.get("estimated"))
    return float(entry), "", False


def score(
    card: dict,
    model: Optional[dict] = None,
    objective: Optional[str] = None,
    estimates: Optional[Dict[str, dict]] = None,
) -> ScoreResult:
    """Score a scorecard. ``estimates`` fill criteria the card leaves out (marked estimated)."""
    model = model or load_model()
    objective = objective or card.get("objective") or "balanced"
    weights = _weights(model, objective)
    rules = model["rules"]
    low, high = model["scale"]
    provided = card.get("scores", {})
    estimates = estimates or {}

    criteria: List[CriterionResult] = []
    missing: List[str] = []
    for spec in model["criteria"]:
        cid = spec["id"]
        if cid in provided and _has_score(provided[cid]):
            value, why, estimated = _coerce(provided[cid])
        elif cid in estimates:
            value, why, _ = _coerce(estimates[cid])
            estimated = True
        else:
            missing.append(cid)
            continue
        if not low <= value <= high:
            raise ValueError(f"{cid}: score {value} outside {low}-{high}")
        criteria.append(
            CriterionResult(
                id=cid,
                name=spec["name"],
                score=value,
                weight=weights[cid],
                critical=bool(spec.get("critical")),
                why=why,
                estimated=estimated,
            )
        )
    if not criteria:
        raise ValueError("scorecard has no scores")

    total_weight = sum(c.weight for c in criteria)
    arithmetic = sum(c.score * c.weight for c in criteria) / total_weight
    geometric = math.exp(sum(c.weight * math.log(c.score) for c in criteria) / total_weight)
    blended = rules["blend_arithmetic"] * arithmetic + rules["blend_geometric"] * geometric

    overall = blended
    caps: List[str] = []
    for c in criteria:
        offset = rules["critical_cap_offset"] if c.critical else rules["any_cap_offset"]
        cap = c.score + offset
        if cap < overall:
            caps.append(
                f"{c.name} = {c.score:g} caps the overall score at {cap:.1f}"
                + (" (critical criterion)" if c.critical else "")
            )
            overall = cap

    red_flags = [
        f"{c.name} is {c.score:g}/10" + (" (critical)" if c.critical else "")
        for c in sorted(criteria, key=lambda c: c.score)
        if c.score < rules["red_flag_below"]
    ]

    gates: List[str] = []
    spec_by_id = {s["id"]: s for s in model["criteria"]}
    for c in criteria:
        gate = spec_by_id[c.id].get("gate")
        if gate is not None and c.score <= gate:
            gates.append(
                f"{c.name} is {c.score:g} (≤ {gate}): platform originality / unoriginal-content "
                "rules may limit distribution or monetisation. Fix before producing."
            )

    band = next(b["label"] for b in rules["bands"] if overall >= b["min"])
    improvements = top_improvements(criteria, model, n=3)
    return ScoreResult(
        title=str(card.get("title", "Untitled")),
        objective=objective,
        criteria=criteria,
        arithmetic=arithmetic,
        geometric=geometric,
        blended=blended,
        overall=overall,
        caps=caps,
        red_flags=red_flags,
        gates=gates,
        band=band,
        improvements=improvements,
        missing=missing,
    )


def top_improvements(criteria: Sequence[CriterionResult], model: dict, n: int = 3) -> List[dict]:
    """Rank fixes by weighted gap to the target, with extra urgency for critical weaknesses."""
    rules = model["rules"]
    target = rules["improvement_target"]
    spec_by_id = {s["id"]: s for s in model["criteria"]}
    ranked = []
    for c in criteria:
        gap = max(0.0, target - c.score)
        if gap == 0:
            continue
        urgency = 1.0
        if c.critical and c.score < rules["red_flag_below"]:
            urgency = 2.0
        elif c.score < rules["red_flag_below"]:
            urgency = 1.5
        ranked.append((c.weight * gap * urgency, c))
    ranked.sort(key=lambda item: item[0], reverse=True)
    out = []
    for impact, c in ranked[:n]:
        spec = spec_by_id[c.id]
        out.append(
            {
                "criterion": c.id,
                "name": c.name,
                "score": c.score,
                "impact": round(impact, 1),
                "question": spec["question"],
                "actions": spec["improve"],
            }
        )
    return out


def compare(results: Sequence[ScoreResult], model: Optional[dict] = None) -> dict:
    """Rank alternatives, show per-criterion winners and call near-ties."""
    model = model or load_model()
    margin = model["rules"]["tie_margin"]
    ranked = sorted(results, key=lambda r: r.overall, reverse=True)
    winners: Dict[str, str] = {}
    for spec in model["criteria"]:
        values = [
            (c.score, result.title)
            for result in results
            for c in result.criteria
            if c.id == spec["id"]
        ]
        if not values:
            continue
        top = max(v for v, _ in values)
        leaders = [title for v, title in values if v == top]
        winners[spec["id"]] = leaders[0] if len(leaders) == 1 else f"tie ({top:g})"
    verdict = f"Make '{ranked[0].title}'."
    if len(ranked) > 1 and ranked[0].overall - ranked[1].overall < margin:
        verdict = (
            f"'{ranked[0].title}' and '{ranked[1].title}' are within {margin} points: "
            "effectively tied. Test both (e.g. as trial/test posts) or combine their strongest parts."
        )
    return {
        "ranking": [
            {"title": r.title, "overall": round(r.overall, 2), "band": r.band, "red_flags": r.red_flags}
            for r in ranked
        ],
        "criterion_winners": winners,
        "verdict": verdict,
    }


# --------------------------------------------------------------------------- render


def render_text(result: ScoreResult) -> str:
    lines = [
        f"SCORECARD: {result.title}  (objective: {result.objective})",
        "=" * 72,
        f"{'Criterion':<24}{'Score':>6}{'Weight':>8}  Why",
        "-" * 72,
    ]
    for c in result.criteria:
        mark = "*" if c.critical else " "
        est = " (est.)" if c.estimated else ""
        lines.append(f"{mark}{c.name:<23}{c.score:>6g}{c.weight:>8.1f}  {c.why}{est}")
    lines += [
        "-" * 72,
        "* = critical criterion (a low score caps the total)",
        f"Weighted mean {result.arithmetic:.2f} · geometric {result.geometric:.2f} · "
        f"blended {result.blended:.2f}",
        f"OVERALL: {result.overall:.2f} / 10 — {result.band}",
    ]
    if result.missing:
        lines.append(f"Not scored (excluded): {', '.join(result.missing)}")
    if result.caps:
        lines.append("Caps applied:")
        lines += [f"  - {cap}" for cap in result.caps]
    if result.gates:
        lines.append("GATES:")
        lines += [f"  ! {gate}" for gate in result.gates]
    if result.red_flags:
        lines.append("Red flags:")
        lines += [f"  - {flag}" for flag in result.red_flags]
    lines.append("Top 3 improvements:")
    for i, imp in enumerate(result.improvements, 1):
        lines.append(f"  {i}. {imp['name']} ({imp['score']:g}/10): {imp['question']}")
        for action in imp["actions"][:2]:
            lines.append(f"     → {action}")
    lines.append("A score is a structured judgment, not a prediction of views.")
    return "\n".join(lines)


def render_compare(comparison: dict) -> str:
    lines = ["COMPARISON", "=" * 72]
    for i, row in enumerate(comparison["ranking"], 1):
        flags = f"  [red flags: {len(row['red_flags'])}]" if row["red_flags"] else ""
        lines.append(f"{i}. {row['title']:<40} {row['overall']:>5.2f}  {row['band']}{flags}")
    lines.append("")
    lines.append("Best per criterion:")
    for cid, title in comparison["criterion_winners"].items():
        lines.append(f"  {cid:<20} {title}")
    lines.append("")
    lines.append(comparison["verdict"])
    return "\n".join(lines)
