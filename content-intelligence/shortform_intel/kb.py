"""Knowledge-base maintenance: check integrity, report statistics, build generated files.

    python -m shortform_intel kb check        # required files, structure, links, data, hooks
    python -m shortform_intel kb stats        # findings and evidence-tag counts per file
    python -m shortform_intel kb build-hooks  # regenerate databases/hook-library.md
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path
from typing import Dict, List, Tuple

from . import KB_ROOT, hooklib

REQUIRED = [
    "MASTER_KNOWLEDGE.md", "CONVENTIONS.md", "ROADMAP.md", "TODO.md", "DECISIONS.md", "README.md",
    "research/psychology.md", "research/attention.md", "research/retention.md", "research/hooks.md",
    "research/storytelling.md", "research/editing.md", "research/platform-algorithms.md", "research/tiktok.md",
    "research/youtube-shorts.md", "research/instagram-reels.md", "research/facebook-reels.md",
    "research/snapchat-spotlight.md", "research/analytics.md", "research/niches.md", "research/trends.md",
    "research/copywriting.md", "research/audience-research.md",
    "databases/hook-library.md", "databases/storytelling-frameworks.md", "databases/editing-techniques.md",
    "databases/viral-patterns.md", "databases/content-formats.md", "databases/case-studies.md",
    "databases/category-playbooks.md",
    "frameworks/video-scoring.md", "frameworks/retention-analysis.md", "frameworks/script-optimization.md",
    "frameworks/platform-adaptation.md", "frameworks/content-research.md", "frameworks/analytics-diagnostics.md",
    "frameworks/production-pipeline.md",
    "templates/video-script.md", "templates/scene-breakdown.md", "templates/video-analysis.md",
    "templates/content-calendar.md", "templates/competitor-analysis.md", "templates/production-package.md",
    "experiments/experiments.md", "experiments/results.md", "experiments/lessons-learned.md",
    "reports/research-progress.md", "reports/knowledge-gaps.md", "reports/monthly-review.md",
]
DATA_FILES = ["scoring.json", "platforms.json", "retention_rules.json", "diagnostics.json", "frameworks.json",
              "angles.json", "categories.json"]
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
TAG_RE = re.compile(r"\[(V|S|M|O|H)\]")
HOOK_MIN = 200


def _md_files(root: Path = KB_ROOT) -> List[Path]:
    return sorted(p for p in root.rglob("*.md") if "node_modules" not in p.parts)


def broken_links(root: Path = KB_ROOT) -> List[Tuple[str, str]]:
    broken = []
    for path in _md_files(root):
        text = path.read_text(encoding="utf-8")
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        text = re.sub(r"`[^`\n]*`", "", text)
        for target in LINK_RE.findall(text):
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue
            file_part = target.split("#", 1)[0]
            if not file_part:
                continue
            resolved = (path.parent / file_part).resolve()
            if not resolved.exists():
                broken.append((str(path.relative_to(root)), target))
    return broken


def check(root: Path = KB_ROOT) -> Dict[str, List[str]]:
    errors: List[str] = []
    warnings: List[str] = []
    for rel in REQUIRED:
        if not (root / rel).exists():
            errors.append(f"missing required file: {rel}")
    for path in sorted((root / "research").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(root)
        if "Part of the Content Intelligence knowledge base" not in text[:600]:
            warnings.append(f"{rel}: header block missing")
        if not TAG_RE.search(text):
            errors.append(f"{rel}: no evidence tags")
        if "## Sources" not in text:
            errors.append(f"{rel}: no Sources section")
        if "## Open questions" not in text:
            warnings.append(f"{rel}: no Open questions / gaps section")
    for name in DATA_FILES:
        path = root / "data" / name
        if not path.exists():
            errors.append(f"missing data file: data/{name}")
            continue
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as err:
            errors.append(f"data/{name}: invalid JSON ({err})")
    hooks = hooklib.load_hooks(hooklib.hook_files(root / "data" / "hooks"))
    report = hooklib.validate_hooks(hooks, min_count=HOOK_MIN)
    errors += [f"hooks: {e}" for e in report.errors]
    warnings += [f"hooks: {w}" for w in report.warnings]
    library = root / "databases" / "hook-library.md"
    if library.exists() and library.read_text(encoding="utf-8") != hooklib.render_markdown(hooks):
        warnings.append("databases/hook-library.md is out of date: run `kb build-hooks`")
    for source, target in broken_links(root):
        errors.append(f"broken link in {source}: {target}")
    return {"errors": errors, "warnings": warnings}


def stats(root: Path = KB_ROOT) -> List[dict]:
    rows = []
    for folder in ("research", "databases", "frameworks"):
        for path in sorted((root / folder).glob("*.md")):
            text = path.read_text(encoding="utf-8")
            tags = Counter(TAG_RE.findall(text))
            rows.append({
                "file": str(path.relative_to(root)),
                "findings": len(re.findall(r"^### ", text, flags=re.M)),
                "tags": dict(tags),
                "urls": len(set(re.findall(r"https?://[^\s)\]>]+", text))),
                "via_search_summary": text.count("via search summary"),
                "unverified_stats": text.count("unverified stat"),
            })
    return rows


def build_hooks(root: Path = KB_ROOT) -> Path:
    hooks = hooklib.load_hooks(hooklib.hook_files(root / "data" / "hooks"))
    report = hooklib.validate_hooks(hooks)
    if not report.ok:
        raise ValueError("hook data has errors; run `python -m shortform_intel.hooklib validate`")
    out = root / "databases" / "hook-library.md"
    out.write_text(hooklib.render_markdown(hooks), encoding="utf-8")
    return out


def render_stats(rows: List[dict]) -> str:
    lines = [f"{'File':<40}{'Find.':>6}{'URLs':>6}  V   S   M   O   H  {'summ.':>6}"]
    total: Counter = Counter()
    for r in rows:
        t = r["tags"]
        total.update(t)
        lines.append(
            f"{r['file']:<40}{r['findings']:>6}{r['urls']:>6} "
            + " ".join(f"{t.get(k, 0):>3}" for k in "VSMOH")
            + f"{r['via_search_summary']:>7}"
        )
    lines.append(f"{'TOTAL':<52} " + " ".join(f"{total.get(k, 0):>3}" for k in "VSMOH"))
    return "\n".join(lines)
