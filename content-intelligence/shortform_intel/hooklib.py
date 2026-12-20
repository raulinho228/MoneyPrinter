"""Hook library: load, validate, search, render and draft hooks.

Data lives in ``data/hooks/part-*.json`` (schema: ``data/hooks/SCHEMA.md``).
Run ``python -m shortform_intel.hooklib validate [files...]`` to check data files.
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass
from difflib import SequenceMatcher
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence

from . import DATA_DIR
from .vocab import CATEGORIES, HOOK_FAMILIES, LENGTH_BANDS, MECHANISMS, MODALITIES

HOOKS_DIR = DATA_DIR / "hooks"

REQUIRED_STR = (
    "id",
    "name",
    "family",
    "structure",
    "explanation",
    "example",
    "first_frame",
    "payoff_requirement",
    "ethics_risk",
    "evidence",
)
REQUIRED_LIST = {
    "modalities": (1, 5),
    "mechanisms": (1, 4),
    "categories": (2, 8),
    "strengths": (2, 4),
    "weaknesses": (2, 4),
    "common_mistakes": (2, 4),
    "variations": (2, 4),
    "best_lengths": (1, 5),
}
ETHICS_LEVELS = ("low", "medium", "high")
EVIDENCE_TAGS = ("V", "S", "M", "O", "H")
SLOT_RE = re.compile(r"\[[A-Z0-9][A-Z0-9 /'&,.-]*\]")


@dataclass
class ValidationReport:
    errors: List[str]
    warnings: List[str]

    @property
    def ok(self) -> bool:
        return not self.errors


def hook_files(directory: Path = HOOKS_DIR) -> List[Path]:
    return sorted(directory.glob("part-*.json"))


def load_hooks(files: Optional[Sequence[Path]] = None) -> List[dict]:
    """Load every hook from the given files (default: all library parts)."""
    hooks: List[dict] = []
    for path in files if files is not None else hook_files():
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        if not isinstance(data, list):
            raise ValueError(f"{path}: top level must be a JSON array")
        hooks.extend(data)
    return hooks


def _norm(text: str) -> str:
    return re.sub(r"[^a-z0-9 ]+", "", text.lower()).strip()


def validate_hooks(hooks: Iterable[dict], min_count: int = 0) -> ValidationReport:
    """Check every hook against SCHEMA.md. Returns errors and warnings."""
    errors: List[str] = []
    warnings: List[str] = []
    hooks = list(hooks)
    seen_ids: Dict[str, int] = {}
    seen_names: Dict[str, str] = {}
    structures: List[tuple] = []

    for index, hook in enumerate(hooks):
        label = hook.get("id") or f"#{index}"
        if not isinstance(hook, dict):
            errors.append(f"{label}: entry is not an object")
            continue
        for key in REQUIRED_STR:
            value = hook.get(key)
            if not isinstance(value, str) or not value.strip():
                errors.append(f"{label}: missing or empty string field '{key}'")
        for key, (low, high) in REQUIRED_LIST.items():
            value = hook.get(key)
            if not isinstance(value, list) or not all(
                isinstance(v, str) and v.strip() for v in value
            ):
                errors.append(f"{label}: '{key}' must be a list of non-empty strings")
                continue
            if not low <= len(value) <= high:
                errors.append(f"{label}: '{key}' needs {low}-{high} items, has {len(value)}")

        family = hook.get("family")
        if family not in HOOK_FAMILIES:
            errors.append(f"{label}: unknown family '{family}'")
        else:
            prefix = HOOK_FAMILIES[family][0]
            if not re.fullmatch(rf"{prefix}-\d{{3}}", str(hook.get("id", ""))):
                errors.append(f"{label}: id must look like {prefix}-001 for family '{family}'")

        for key, vocab in (
            ("modalities", MODALITIES),
            ("mechanisms", MECHANISMS),
            ("categories", CATEGORIES),
            ("best_lengths", LENGTH_BANDS),
        ):
            for value in hook.get(key) or []:
                if isinstance(value, str) and value not in vocab:
                    errors.append(f"{label}: '{value}' is not a valid {key[:-1]}")

        if hook.get("ethics_risk") not in ETHICS_LEVELS:
            errors.append(f"{label}: ethics_risk must be one of {ETHICS_LEVELS}")
        elif hook["ethics_risk"] in ("medium", "high") and not str(
            hook.get("ethics_note", "")
        ).strip():
            errors.append(f"{label}: ethics_note required when ethics_risk is {hook['ethics_risk']}")
        if hook.get("evidence") not in EVIDENCE_TAGS:
            errors.append(f"{label}: evidence must be one of {EVIDENCE_TAGS}")

        structure = str(hook.get("structure", ""))
        if structure and not SLOT_RE.search(structure):
            warnings.append(f"{label}: structure has no [SLOTS]; is it a template?")

        hook_id = str(hook.get("id", ""))
        if hook_id in seen_ids:
            errors.append(f"{label}: duplicate id")
        seen_ids[hook_id] = index
        name_key = _norm(str(hook.get("name", "")))
        if name_key and name_key in seen_names:
            errors.append(f"{label}: duplicate name (also {seen_names[name_key]})")
        seen_names[name_key] = hook_id
        structures.append((hook_id, _norm(SLOT_RE.sub("", structure))))

    # Near-duplicate structures: same skeleton with different words.
    for i, (id_a, sa) in enumerate(structures):
        for id_b, sb in structures[i + 1 :]:
            if sa and sb and SequenceMatcher(None, sa, sb).ratio() > 0.9:
                warnings.append(f"{id_a} and {id_b}: structures are very similar; merge?")

    if len(hooks) < min_count:
        errors.append(f"library has {len(hooks)} hooks; at least {min_count} required")
    return ValidationReport(errors=errors, warnings=warnings)


# --------------------------------------------------------------------------- search


def search_hooks(
    hooks: Sequence[dict],
    text: str = "",
    family: Optional[str] = None,
    category: Optional[str] = None,
    modality: Optional[str] = None,
    mechanism: Optional[str] = None,
    length: Optional[str] = None,
    max_risk: str = "high",
) -> List[dict]:
    """Filter hooks. ``text`` matches name, structure, explanation and example."""
    allowed_risk = ETHICS_LEVELS[: ETHICS_LEVELS.index(max_risk) + 1]
    words = [w for w in _norm(text).split() if w]
    results = []
    for hook in hooks:
        if family and hook.get("family") != family:
            continue
        if category and category not in hook.get("categories", []):
            continue
        if modality and modality not in hook.get("modalities", []):
            continue
        if mechanism and mechanism not in hook.get("mechanisms", []):
            continue
        if length and length not in hook.get("best_lengths", []):
            continue
        if hook.get("ethics_risk", "low") not in allowed_risk:
            continue
        if words:
            haystack = _norm(
                " ".join(
                    str(hook.get(k, ""))
                    for k in ("name", "structure", "explanation", "example")
                )
            )
            if not all(w in haystack for w in words):
                continue
        results.append(hook)
    return results


def slots(structure: str) -> List[str]:
    """Return the [SLOT] names in a structure, in order, without duplicates."""
    found = []
    for match in SLOT_RE.findall(structure):
        name = match[1:-1]
        if name not in found:
            found.append(name)
    return found


def fill(structure: str, values: Dict[str, str]) -> str:
    """Fill [SLOTS] from ``values`` (case-insensitive keys); unknown slots stay visible."""
    lookup = {k.upper(): v for k, v in values.items()}

    def repl(match: "re.Match[str]") -> str:
        return lookup.get(match.group(0)[1:-1], match.group(0))

    return SLOT_RE.sub(repl, structure)


# --------------------------------------------------------------------------- render


def render_markdown(hooks: Sequence[dict]) -> str:
    """Render the full hook library as Markdown (databases/hook-library.md)."""
    by_family: Dict[str, List[dict]] = {key: [] for key in HOOK_FAMILIES}
    for hook in hooks:
        by_family.setdefault(hook["family"], []).append(hook)

    lines = [
        "# Hook Library",
        "> Part of the Content Intelligence knowledge base · Generated from `data/hooks/*.json` by",
        "> `python -m shortform_intel kb build-hooks`. Do not edit by hand: edit the JSON and rebuild.",
        "> Related: [hook research](../research/hooks.md) · [psychology](../research/psychology.md) ·"
        " [attention](../research/attention.md) · [scoring](../frameworks/video-scoring.md)",
        "",
        f"**{len(hooks)} hook structures in {sum(1 for v in by_family.values() if v)} families.** "
        "Each entry is an underlying *structure* (a reusable template with `[SLOTS]`), not a stock "
        "line. Write original hooks by filling the slots with your own specifics, then check the "
        "payoff requirement: a hook the video does not pay off is a broken promise, and it "
        "costs retention and trust.",
        "",
        "Evidence tags follow [CONVENTIONS.md](../CONVENTIONS.md): most structures are **[O]** "
        "(practitioner opinion) built on mechanisms with research behind them (see "
        "`evidence_note`). No hook structure has been proven to cause views; test them "
        "(see [experiments](../experiments/experiments.md)).",
        "",
        "## How to use this library",
        "",
        "1. Filter by category, modality, mechanism or length: "
        "`python -m shortform_intel hooks search --category science --length 15-30s`.",
        "2. Draft 10 or more candidates from different families: "
        "`python -m shortform_intel hooks draft --topic \"...\" --category ...`.",
        "3. Score candidates with the hook criteria in [video-scoring](../frameworks/video-scoring.md) "
        "and keep the best two for testing.",
        "4. Make sure frame 1, the first spoken line and the on-screen text all say the same thing.",
        "",
        "## Families",
        "",
        "| Family | Prefix | Covers | Count |",
        "|--------|--------|--------|-------|",
    ]
    for key, (prefix, desc) in HOOK_FAMILIES.items():
        lines.append(f"| [{key}](#{key}) | {prefix} | {desc} | {len(by_family.get(key, []))} |")
    lines.append("")

    for key, (prefix, desc) in HOOK_FAMILIES.items():
        family_hooks = sorted(by_family.get(key, []), key=lambda h: h["id"])
        if not family_hooks:
            continue
        lines += [f"## {key}", "", f"_{desc}_", ""]
        for hook in family_hooks:
            lines += [
                f"### {hook['id']} · {hook['name']}",
                "",
                f"**Structure:** `{hook['structure']}`",
                "",
                hook["explanation"],
                "",
                f"- **Example:** {hook['example']}",
                f"- **First frame:** {hook['first_frame']}",
                f"- **Modalities:** {', '.join(hook['modalities'])} · "
                f"**Mechanisms:** {', '.join(hook['mechanisms'])} · "
                f"**Best lengths:** {', '.join(hook['best_lengths'])}",
                f"- **Categories:** {', '.join(hook['categories'])}",
                f"- **Strengths:** {'; '.join(hook['strengths'])}",
                f"- **Weaknesses:** {'; '.join(hook['weaknesses'])}",
                f"- **Common mistakes:** {'; '.join(hook['common_mistakes'])}",
                f"- **Variations:** {'; '.join(hook['variations'])}",
                f"- **Payoff requirement:** {hook['payoff_requirement']}",
                f"- **Ethics risk:** {hook['ethics_risk']}"
                + (f" ({hook['ethics_note']})" if hook.get("ethics_note") else ""),
                f"- **Evidence:** [{hook['evidence']}]"
                + (f" {hook['evidence_note']}" if hook.get("evidence_note") else ""),
                "",
            ]
    return "\n".join(lines).rstrip() + "\n"


def _main(argv: Sequence[str]) -> int:
    if not argv or argv[0] != "validate":
        print("usage: python -m shortform_intel.hooklib validate [files...]", file=sys.stderr)
        return 2
    files = [Path(p) for p in argv[1:]] or hook_files()
    hooks = load_hooks(files)
    report = validate_hooks(hooks)
    for warning in report.warnings:
        print(f"warning: {warning}")
    for error in report.errors:
        print(f"error: {error}")
    print(f"{len(hooks)} hooks checked: {len(report.errors)} errors, {len(report.warnings)} warnings")
    return 0 if report.ok else 1


if __name__ == "__main__":
    raise SystemExit(_main(sys.argv[1:]))
