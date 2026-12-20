from pathlib import Path

from shortform_intel import analytics, platforms

SAMPLE = Path(__file__).resolve().parent.parent / "examples" / "analytics" / "sample-shorts.csv"


def statuses(checks):
    return {c.check: c.status for c in checks}


def test_every_spec_has_a_status_and_source():
    for key, p in platforms.load_platforms().items():
        for name, spec in p["specs"].items():
            assert spec["status"] in ("verified", "reported", "unverified"), (key, name)
            assert spec.get("source"), (key, name)


def test_youtube_length_aspect_and_music():
    pkg = {"duration_s": 200, "width": 1920, "height": 1080, "uses_copyrighted_music": True}
    s = statuses(platforms.check_package(pkg, "youtube-shorts"))
    assert s["length"] == "fail" and s["aspect"] == "fail" and s["music"] == "fail"


def test_instagram_hashtags_watermark_and_safe_zone():
    pkg = {"duration_s": 30, "aspect": "9:16", "hashtags": ["#a"] * 8, "has_watermark": True,
           "text_regions": [{"label": "cta", "top": 0.85, "bottom": 0.95, "left": 0.1, "right": 0.9}]}
    s = statuses(platforms.check_package(pkg, "instagram-reels"))
    assert s["hashtags"] == "warn" and s["originality"] == "fail" and s["safe-zone"] == "warn"


def test_tiktok_monetisation_threshold():
    s = statuses(platforms.check_package({"duration_s": 45, "monetize": True}, "tiktok"))
    assert s["monetization"] == "warn"


def test_adaptation_plan_covers_all_platforms():
    plan = platforms.adaptation_plan({"duration_s": 30, "aspect": "9:16"})
    assert set(plan) == set(platforms.load_platforms())
    assert all(entry["adapt"] for entry in plan.values())


def test_analytics_diagnoses_sample():
    report = analytics.diagnose(analytics.load_rows(SAMPLE))
    found = {v["id"]: {d["id"] for d in v["diagnoses"]} for v in report["videos"]}
    assert "S4" in found["v03"] and "S11" in found["v03"]
    assert {"S1", "S7"} <= found["v04"]
    assert "S8" in found["v05"]
    assert "S2" in found["v08"]
    assert "S3" in found["v09"]
    assert not found["v06"]


def test_analytics_small_baseline_warning_and_aliases():
    rows = analytics.normalise_rows([{"Plays": "1,000", "Duration": "0:30", "Viewed vs swiped": "70%"}])
    assert rows[0]["views"] == 1000 and rows[0]["length_s"] == 30 and rows[0]["opening_pct"] == 70
    report = analytics.diagnose(rows)
    assert report["warnings"]
