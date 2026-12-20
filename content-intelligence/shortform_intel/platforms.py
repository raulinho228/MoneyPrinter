"""Platform fit checks and adaptation plans (Phase 7).

A *package* describes one finished video version (JSON)::

    {
      "title": "Why bridges hum",
      "duration_s": 32,
      "aspect": "9:16",
      "width": 1080, "height": 1920,
      "caption": "Why do some bridges hum in the wind? ...",
      "hashtags": ["#engineering", "#bridges"],
      "has_watermark": false,
      "uses_copyrighted_music": false,
      "realistic_ai_content": false,
      "monetize": true,
      "reused_content": false,
      "text_regions": [{"label": "hook text", "top": 0.08, "bottom": 0.18, "left": 0.1, "right": 0.9}]
    }

``text_regions`` are fractions of frame height/width (0 = top/left). Every check reports the
status of the spec it relies on, so unverified limits are never presented as rules.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence

from . import DATA_DIR
from .vocab import PLATFORMS

PLATFORMS_FILE = DATA_DIR / "platforms.json"


def load_platforms(path: Path = PLATFORMS_FILE) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))["platforms"]


@dataclass
class Check:
    platform: str
    check: str
    status: str  # pass, warn, fail, info
    message: str
    spec_status: str = ""

    def to_dict(self) -> dict:
        return {
            "platform": self.platform,
            "check": self.check,
            "status": self.status,
            "message": self.message,
            "spec_status": self.spec_status,
        }


def _spec(platform: dict, key: str) -> Optional[dict]:
    return platform.get("specs", {}).get(key)


def _ratio(package: dict) -> Optional[float]:
    if package.get("width") and package.get("height"):
        return float(package["width"]) / float(package["height"])
    aspect = str(package.get("aspect", ""))
    if ":" in aspect:
        w, h = aspect.split(":", 1)
        try:
            return float(w) / float(h)
        except ValueError:
            return None
    return None


def check_package(package: dict, platform_key: str, platforms: Optional[dict] = None) -> List[Check]:
    platforms = platforms or load_platforms()
    if platform_key not in platforms:
        raise ValueError(f"unknown platform '{platform_key}' (known: {', '.join(platforms)})")
    p = platforms[platform_key]
    out: List[Check] = []

    def add(check: str, status: str, message: str, spec: Optional[dict] = None) -> None:
        out.append(Check(platform_key, check, status, message, (spec or {}).get("status", "")))

    duration = package.get("duration_s")
    spec = _spec(p, "max_length_s")
    if duration is not None and spec:
        limit = spec.get("planning_value")
        if limit is None:
            add("length", "pass", f"{duration:.0f}s; no length cap documented ({spec.get('note', '')})", spec)
        elif duration > limit:
            status = "fail" if spec.get("status") == "verified" else "warn"
            add("length", status, f"{duration:.0f}s exceeds the {limit}s planning limit. {spec.get('note', '')}", spec)
        else:
            add("length", "pass", f"{duration:.0f}s is within {limit}s.", spec)

    mon = _spec(p, "monetization_min_length_s")
    if mon and package.get("monetize") and duration is not None:
        if duration <= mon["planning_value"]:
            add("monetization", "warn", f"Monetisation needs more than {mon['planning_value']}s. {mon.get('note', '')}", mon)
        else:
            add("monetization", "pass", f"Long enough for the monetisation threshold ({mon['planning_value']}s).", mon)

    cid = _spec(p, "content_id_over_60s")
    if cid and package.get("uses_copyrighted_music") and duration is not None and duration > cid["planning_value"]:
        add("music", "fail", f"Copyrighted music in a Short over {cid['planning_value']}s risks a block. {cid.get('note', '')}", cid)
    elif package.get("uses_copyrighted_music"):
        add("music", "warn", "Copyrighted music: use the platform's licensed library and check business-account rules.")

    ratio = _ratio(package)
    if ratio is not None:
        if ratio > 1.0:
            add("aspect", "fail", f"Landscape ({ratio:.2f}). Short-form feeds need vertical; on YouTube a landscape video is not a Short.",
                _spec(p, "aspect_ratio"))
        elif abs(ratio - 9 / 16) > 0.02:
            add("aspect", "warn", f"Aspect {ratio:.3f} is not 9:16 (0.5625); expect bars or crops.", _spec(p, "aspect_ratio"))
        else:
            add("aspect", "pass", "9:16 vertical.", _spec(p, "aspect_ratio"))
    if package.get("height") and int(package["height"]) < 1280:
        add("resolution", "warn", f"Height {package['height']}px is low; export at least 1080x1920 if the source allows.",
            _spec(p, "resolution"))

    caption = package.get("caption")
    cap_spec = _spec(p, "caption_limit_chars")
    if caption is not None and cap_spec and cap_spec.get("planning_value"):
        limit = cap_spec["planning_value"]
        status = "pass" if len(caption) <= limit else ("fail" if cap_spec.get("status") == "verified" else "warn")
        add("caption", status, f"Caption {len(caption)}/{limit} characters.", cap_spec)

    title = package.get("title")
    title_spec = _spec(p, "title_limit_chars")
    if title is not None and title_spec:
        limit = title_spec["planning_value"]
        status = "pass" if len(title) <= limit else "warn"
        add("title", status, f"Title {len(title)}/{limit} characters.", title_spec)

    tags = package.get("hashtags") or []
    tag_spec = _spec(p, "hashtag_limit")
    if tag_spec:
        limit = tag_spec.get("planning_value")
        if limit is not None and len(tags) > limit:
            add("hashtags", "warn", f"{len(tags)} hashtags; planning limit is {limit}. {tag_spec.get('note', '')}", tag_spec)
        elif tags:
            add("hashtags", "pass", f"{len(tags)} hashtags.", tag_spec)

    if package.get("has_watermark"):
        add("originality", "fail", "Watermark from another app: platforms down-rank or exclude watermarked reposts. Export a clean master.")
    if package.get("reused_content"):
        add("originality", "warn", "Reused or third-party content: add substantial original value (narration, analysis, footage). " + p.get("originality", ""))
    if package.get("realistic_ai_content"):
        add("disclosure", "warn", "Realistic AI-generated or altered content: apply the platform's AI/synthetic content label.")

    zone = p.get("safe_zone")
    for region in package.get("text_regions") or []:
        if not zone:
            break
        problems = []
        if region.get("top", 1) < zone["top"]:
            problems.append("top")
        if region.get("bottom", 0) > 1 - zone["bottom"]:
            problems.append("bottom")
        if region.get("right", 0) > 1 - zone["right"]:
            problems.append("right")
        if region.get("left", 1) < zone["left"]:
            problems.append("left")
        if problems:
            add("safe-zone", "warn", f"'{region.get('label', 'text')}' extends into the {', '.join(problems)} UI area "
                f"(approximate safe zone, [{zone.get('evidence', 'O')}]).")
        else:
            add("safe-zone", "pass", f"'{region.get('label', 'text')}' is inside the approximate safe zone.")
    return out


def adaptation_plan(package: dict, platform_keys: Sequence[str] = PLATFORMS, platforms: Optional[dict] = None) -> Dict[str, dict]:
    """Checks plus the platform's adaptation notes, for each requested platform."""
    platforms = platforms or load_platforms()
    plan = {}
    for key in platform_keys:
        checks = check_package(package, key, platforms)
        p = platforms[key]
        plan[key] = {
            "name": p["name"],
            "checks": [c.to_dict() for c in checks],
            "fails": sum(1 for c in checks if c.status == "fail"),
            "warnings": sum(1 for c in checks if c.status == "warn"),
            "adapt": p.get("adaptation", []),
            "length_guidance": p.get("length_guidance", {}).get("note", ""),
            "native_features": p.get("native_features", []),
            "research": p.get("research", ""),
        }
    return plan


def render_plan(plan: Dict[str, dict]) -> str:
    icons = {"pass": "ok  ", "warn": "WARN", "fail": "FAIL", "info": "info"}
    lines = ["PLATFORM FIT AND ADAPTATION", "=" * 72]
    for key, entry in plan.items():
        lines.append(f"\n{entry['name']}  ({entry['fails']} fail, {entry['warnings']} warn) — {entry['research']}")
        for c in entry["checks"]:
            spec = f" [spec: {c['spec_status']}]" if c["spec_status"] and c["spec_status"] != "verified" else ""
            lines.append(f"  {icons.get(c['status'], c['status'])} {c['check']:<12} {c['message']}{spec}")
        if entry["length_guidance"]:
            lines.append(f"  Length: {entry['length_guidance']}")
        lines.append("  Adapt:")
        lines += [f"    - {a}" for a in entry["adapt"]]
    lines.append("\nSpecs marked 'reported' or 'unverified' are planning defaults: re-check them before publishing.")
    return "\n".join(lines)
