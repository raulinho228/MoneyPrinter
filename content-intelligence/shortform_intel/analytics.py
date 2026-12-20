"""Performance analytics and diagnostics (Phase 11).

Input: CSV or JSON rows, one per video. Recognised columns (others are kept but ignored):

    id, title, platform, published, length_s, views, reach, avg_watch_s, avg_pct,
    completion_pct, opening_pct, likes, comments, shares, saves, follows, profile_visits,
    search_pct, nonfollower_pct, views_day1, views_day7

``opening_pct`` is the platform's opening metric: YouTube "viewed (vs swiped away)" %,
Instagram 100 - skip rate, or retention at 3 s elsewhere. Rates are per 1,000 reach (per
1,000 views if reach is missing). Every video is compared with the account's own median
(research/analytics.md ANL-17), and diagnoses are hypotheses to check (ANL-27).
"""

from __future__ import annotations

import csv
import json
import statistics
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Sequence

from . import DATA_DIR

DIAGNOSTICS_FILE = DATA_DIR / "diagnostics.json"

NUMERIC = (
    "length_s", "views", "reach", "avg_watch_s", "avg_pct", "completion_pct", "opening_pct",
    "likes", "comments", "shares", "saves", "follows", "profile_visits", "search_pct",
    "nonfollower_pct", "views_day1", "views_day7",
)
ALIASES = {
    "duration": "length_s", "duration_s": "length_s", "length": "length_s",
    "plays": "views", "impressions": "views", "accounts_reached": "reach",
    "average_watch_time": "avg_watch_s", "avg_view_duration": "avg_watch_s",
    "average_view_duration": "avg_watch_s", "avg_watch_time": "avg_watch_s",
    "average_percentage_viewed": "avg_pct", "avg_percentage_viewed": "avg_pct",
    "watched_full_video": "completion_pct", "completion": "completion_pct", "completion_rate": "completion_pct",
    "viewed_vs_swiped": "opening_pct", "viewed": "opening_pct", "stayed_to_watch": "opening_pct",
    "retention_3s": "opening_pct", "sends": "shares", "subscribers": "follows",
    "subscribers_gained": "follows", "new_followers": "follows", "profile_views": "profile_visits",
}
#: Metrics computed per video and compared with the baseline.
DERIVED = (
    "views", "reach_or_views", "opening", "hold", "completion", "loop_index", "share_rate",
    "save_rate", "comment_rate", "like_rate", "follow_rate", "profile_rate", "profile_to_follow",
    "engagement_rate", "search_share", "decay",
)
RATE_METRICS = ("share_rate", "save_rate", "comment_rate", "like_rate", "follow_rate", "profile_rate")


def load_rules(path: Path = DIAGNOSTICS_FILE) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _clean_key(key: str) -> str:
    k = key.strip().lower().replace(" ", "_").replace("-", "_").replace("%", "pct")
    return ALIASES.get(k, k)


def _number(value) -> Optional[float]:
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).strip().replace(",", "").replace("%", "")
    if not text:
        return None
    if ":" in text:  # m:ss durations
        parts = [float(p) for p in text.split(":")]
        total = 0.0
        for part in parts:
            total = total * 60 + part
        return total
    try:
        return float(text)
    except ValueError:
        return None


def load_rows(path: Path) -> List[dict]:
    path = Path(path)
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        data = json.loads(text)
        rows = data.get("videos", data) if isinstance(data, dict) else data
    else:
        rows = list(csv.DictReader(text.splitlines()))
    return normalise_rows(rows)


def normalise_rows(rows: Sequence[dict]) -> List[dict]:
    out = []
    for i, row in enumerate(rows):
        clean = {_clean_key(k): v for k, v in row.items() if k}
        for key in NUMERIC:
            if key in clean:
                clean[key] = _number(clean[key])
        clean.setdefault("id", str(i + 1))
        clean.setdefault("title", clean.get("id"))
        out.append(clean)
    return out


def derive(row: dict) -> Dict[str, Optional[float]]:
    """Compute the comparison metrics for one video (None when inputs are missing)."""
    views = row.get("views")
    reach = row.get("reach")
    base = reach or views
    length = row.get("length_s")

    def per_k(key: str) -> Optional[float]:
        value = row.get(key)
        return value / base * 1000 if value is not None and base else None

    hold = None
    if row.get("avg_pct") is not None:
        hold = row["avg_pct"] / 100.0
    elif row.get("avg_watch_s") is not None and length:
        hold = row["avg_watch_s"] / length
    loop = None
    if views and reach:
        loop = views / reach
    elif hold is not None and hold > 1:
        loop = hold
    engagement_parts = [row.get(k) for k in ("likes", "comments", "shares", "saves")]
    engagement = (
        sum(v for v in engagement_parts if v is not None) / base * 1000
        if base and any(v is not None for v in engagement_parts)
        else None
    )
    decay = None
    if row.get("views_day1") and row.get("views_day7") is not None:
        decay = row["views_day7"] / row["views_day1"]
    profile_to_follow = None
    if row.get("profile_visits") and row.get("follows") is not None:
        profile_to_follow = row["follows"] / row["profile_visits"]
    return {
        "views": views,
        "reach_or_views": base,
        "opening": row.get("opening_pct"),
        "hold": hold,
        "completion": row.get("completion_pct"),
        "loop_index": loop,
        "share_rate": per_k("shares"),
        "save_rate": per_k("saves"),
        "comment_rate": per_k("comments"),
        "like_rate": per_k("likes"),
        "follow_rate": per_k("follows"),
        "profile_rate": per_k("profile_visits"),
        "profile_to_follow": profile_to_follow,
        "engagement_rate": engagement,
        "search_share": row.get("search_pct"),
        "decay": decay,
    }


@dataclass
class VideoDiagnosis:
    id: str
    title: str
    platform: str
    metrics: Dict[str, Optional[float]]
    ratios: Dict[str, Optional[float]]
    diagnoses: List[dict] = field(default_factory=list)
    notes: List[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        def r(v):
            return None if v is None else round(v, 3)
        return {
            "id": self.id,
            "title": self.title,
            "platform": self.platform,
            "metrics": {k: r(v) for k, v in self.metrics.items()},
            "vs_median": {k: r(v) for k, v in self.ratios.items()},
            "diagnoses": self.diagnoses,
            "notes": self.notes,
        }


def baseline(derived_rows: Sequence[Dict[str, Optional[float]]]) -> Dict[str, Optional[float]]:
    out: Dict[str, Optional[float]] = {}
    for key in DERIVED:
        values = [d[key] for d in derived_rows if d.get(key) is not None]
        out[key] = statistics.median(values) if values else None
    return out


def _resolve(value, thresholds: dict) -> float:
    return float(thresholds[value]) if isinstance(value, str) else float(value)


def diagnose(rows: Sequence[dict], rules: Optional[dict] = None, baseline_override: Optional[dict] = None) -> dict:
    rules = rules or load_rules()
    thresholds = rules["thresholds"]
    by_platform: Dict[str, List[dict]] = {}
    for row in rows:
        by_platform.setdefault(str(row.get("platform") or "all"), []).append(row)

    results: List[VideoDiagnosis] = []
    baselines: Dict[str, dict] = {}
    warnings: List[str] = []
    for platform, items in by_platform.items():
        derived_rows = [derive(row) for row in items]
        base = dict(baseline(derived_rows))
        if baseline_override:
            base.update({k: v for k, v in baseline_override.items() if k in DERIVED})
        baselines[platform] = base
        if len(items) < thresholds["min_baseline_videos"] and not baseline_override:
            warnings.append(
                f"{platform}: only {len(items)} videos in the baseline (fewer than "
                f"{thresholds['min_baseline_videos']}); medians are unstable (research/analytics.md ANL-19)."
            )
        for row, metrics in zip(items, derived_rows):
            ratios = {}
            for key in DERIVED:
                value, med = metrics.get(key), base.get(key)
                ratios[key] = value / med if value is not None and med else None
            rates_down = sum(1 for k in RATE_METRICS if ratios.get(k) is not None and ratios[k] < 0.8)
            ratios["rates_down"] = float(rates_down)
            item = VideoDiagnosis(
                id=str(row.get("id")), title=str(row.get("title")), platform=platform,
                metrics=metrics, ratios=ratios,
            )
            if metrics.get("reach_or_views") is not None and metrics["reach_or_views"] < thresholds["min_reach_for_rates"]:
                item.notes.append(
                    f"Reach {metrics['reach_or_views']:.0f} is small: per-1K rates are noisy."
                )
            for rule in rules["rules"]:
                matched = True
                evidence = []
                for metric, op, target in rule["when"]:
                    ratio = ratios.get(metric)
                    if ratio is None:
                        matched = False
                        break
                    limit = _resolve(target, thresholds)
                    ok = ratio < limit if op == "<" else ratio >= limit
                    if not ok:
                        matched = False
                        break
                    if metric == "rates_down":
                        evidence.append(f"{int(ratio)} engagement rates below 0.8× median")
                    else:
                        evidence.append(f"{metric} {ratio:.2f}× median")
                if matched:
                    item.diagnoses.append({
                        "id": rule["id"],
                        "symptom": rule["symptom"],
                        "evidence": evidence,
                        "possible_causes": rule["causes"],
                        "check": rule["checks"],
                        "try": rule["changes"],
                        "see": rule.get("see", ""),
                    })
            results.append(item)
    return {
        "baselines": {p: {k: (None if v is None else round(v, 3)) for k, v in b.items()} for p, b in baselines.items()},
        "videos": [r.to_dict() for r in results],
        "warnings": warnings,
        "note": "Diagnoses are hypotheses relative to this account's own median, not verdicts. "
                "Change one thing at a time and log it in experiments/experiments.md.",
    }


def render_text(report: dict) -> str:
    lines = ["ANALYTICS DIAGNOSIS", "=" * 72]
    for warning in report["warnings"]:
        lines.append(f"! {warning}")
    for platform, base in report["baselines"].items():
        shown = ", ".join(f"{k}={v:g}" for k, v in base.items() if v is not None)
        lines.append(f"Baseline ({platform}, medians): {shown}")
    for video in report["videos"]:
        lines.append("")
        lines.append(f"■ {video['title']}  [{video['platform']}]")
        ratios = video["vs_median"]
        key_metrics = ("views", "opening", "hold", "completion", "share_rate", "save_rate", "follow_rate")
        lines.append("  vs median: " + ", ".join(
            f"{k} {ratios[k]:.2f}×" for k in key_metrics if ratios.get(k) is not None
        ))
        for note in video["notes"]:
            lines.append(f"  note: {note}")
        if not video["diagnoses"]:
            lines.append("  No rule matched: nothing stands out against the baseline.")
        for d in video["diagnoses"]:
            lines.append(f"  {d['id']} {d['symptom']} ({'; '.join(d['evidence'])})")
            lines.append(f"     possible causes: {'; '.join(d['possible_causes'][:4])}")
            lines.append(f"     check: {'; '.join(d['check'][:3])}")
            lines.append(f"     try: {'; '.join(d['try'][:3])}")
    lines.append("")
    lines.append(report["note"])
    return "\n".join(lines)
