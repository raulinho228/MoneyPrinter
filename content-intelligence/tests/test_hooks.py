from shortform_intel import hooklib
from shortform_intel.vocab import HOOK_FAMILIES


def test_library_has_200_valid_distinct_hooks():
    hooks = hooklib.load_hooks()
    report = hooklib.validate_hooks(hooks, min_count=200)
    assert report.ok, report.errors[:10]
    assert len(hooks) >= 200
    assert {h["family"] for h in hooks} == set(HOOK_FAMILIES)


def test_validator_catches_problems():
    bad = [{"id": "CUR-1", "name": "x", "family": "curiosity", "ethics_risk": "medium", "evidence": "Z"}]
    report = hooklib.validate_hooks(bad)
    text = " ".join(report.errors)
    assert "id must look like" in text
    assert "ethics_note required" in text
    assert "evidence must be one of" in text


def test_search_and_fill():
    hooks = hooklib.load_hooks()
    science = hooklib.search_hooks(hooks, category="science", max_risk="low")
    assert science and all("science" in h["categories"] and h["ethics_risk"] == "low" for h in science)
    assert hooklib.fill("Why [TOPIC] is [ADJ]", {"topic": "rust"}) == "Why rust is [ADJ]"
    assert hooklib.slots("[A] and [B] then [A]") == ["A", "B"]


def test_markdown_render_matches_committed_library():
    hooks = hooklib.load_hooks()
    rendered = hooklib.render_markdown(hooks)
    assert f"**{len(hooks)} hook structures" in rendered
    committed = (hooklib.DATA_DIR.parent / "databases" / "hook-library.md").read_text(encoding="utf-8")
    assert committed == rendered, "run: python -m shortform_intel kb build-hooks"
