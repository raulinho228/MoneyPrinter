import json
from pathlib import Path

import pytest

from shortform_intel import analyze, develop
from shortform_intel.__main__ import main

KB = Path(__file__).resolve().parent.parent
STRONG = KB / "examples" / "scripts" / "strong-version.txt"


def test_beat_shares_sum_to_one():
    for fw in json.loads((develop.DATA_DIR / "frameworks.json").read_text())["frameworks"]:
        assert abs(sum(b["share"] for b in fw["beats"]) - 1.0) < 1e-6, fw["id"]


def test_categories_reference_known_frameworks_and_families():
    frameworks = {f["id"] for f in json.loads((develop.DATA_DIR / "frameworks.json").read_text())["frameworks"]}
    cats = json.loads((develop.DATA_DIR / "categories.json").read_text())["categories"]
    from shortform_intel.vocab import CATEGORIES, HOOK_FAMILIES
    assert set(cats) == set(CATEGORIES)
    for name, c in cats.items():
        assert set(c["frameworks"]) <= frameworks, name
        assert set(c["hook_families"]) <= set(HOOK_FAMILIES), name


def test_develop_produces_all_steps():
    package = develop.develop(develop.Brief(idea="Why bridges hum", category="science", length_s=30))
    for key in ("audience", "research_checklist", "angles", "concepts", "hooks", "structure", "script", "scenes",
                "editing", "retention_plan", "platform_versions", "titles_captions", "evaluation", "weaknesses",
                "improvements"):
        assert package[key], key
    assert len(package["hooks"]) >= 10
    assert len({h["family"] for h in package["hooks"]}) >= 5
    assert package["structure"]["beats"][-1]["end"] == pytest.approx(30, abs=0.2)
    md = develop.render_markdown(package)
    assert all(f"## {n}." in md for n in range(1, 16))


def test_develop_rejects_bad_brief():
    with pytest.raises(ValueError):
        develop.develop(develop.Brief(idea="x", category="cooking"))


def test_export_moneyprinter():
    payload = develop.export_moneyprinter(STRONG.read_text(), subject="bridges")
    assert payload["videoSubject"] == "bridges" and "This bridge hums" in payload["customPrompt"]
    with pytest.raises(ValueError):
        develop.export_moneyprinter("---\n[0:00] VO: [WRITE: hook]\n", subject="x")


def test_ollama_errors_are_reported(monkeypatch):
    monkeypatch.setenv("OLLAMA_BASE_URL", "http://127.0.0.1:9")
    with pytest.raises(RuntimeError):
        develop.ollama_generate("hi", timeout=2)


def test_classify_hook_and_analyze(tmp_path):
    fams = {f["family"] for f in analyze.classify_hook("Stop rinsing chicken: everyone thinks it's cleaner?")}
    assert {"contrarian", "question"} <= fams
    transcript = tmp_path / "t.srt"
    transcript.write_text("1\n00:00:00,000 --> 00:00:03,000\nHey guys welcome back to my channel\n\n"
                          "2\n00:00:03,000 --> 00:00:09,000\nToday we talk about bridges and why they hum\n")
    result = analyze.analyze_video(transcript, category="science", topic="bridges")
    assert any(w.startswith("R02") for w in result["weaknesses"])
    assert result["improved_hook_alternatives"]


@pytest.mark.parametrize("argv", [
    ["retention", str(STRONG), "--no-beats"],
    ["hooks", "search", "--category", "science", "--limit", "3"],
    ["hooks", "show", "CUR-001"],
    ["hooks", "draft", "--topic", "rust", "--category", "tutorials", "--n", "3"],
    ["hooks", "validate"],
    ["analytics", str(KB / "examples" / "analytics" / "sample-shorts.csv")],
    ["analyze", str(STRONG), "--category", "science"],
    ["develop", "--idea", "Why bridges hum", "--category", "science", "--length", "30"],
    ["kb", "stats"],
])
def test_cli_commands_run(argv, capsys):
    assert main(argv) == 0
    assert capsys.readouterr().out.strip()


def test_cli_score_and_platform(tmp_path, capsys):
    card = tmp_path / "card.txt"
    card.write_text("title: A\nhook: 8\nclarity: 7\npayoff: 6\n")
    assert main(["score", str(card), "--script", str(STRONG)]) == 0
    pkg = tmp_path / "pkg.json"
    pkg.write_text(json.dumps({"duration_s": 30, "aspect": "9:16"}))
    assert main(["platform", str(pkg), "--platforms", "tiktok"]) == 0
    assert "TikTok" in capsys.readouterr().out


def test_cli_reports_errors(capsys):
    assert main(["develop", "--idea", " ", "--category", "science"]) == 2
    assert "error:" in capsys.readouterr().err


def test_knowledge_base_check_passes():
    from shortform_intel import kb
    result = kb.check()
    assert result["errors"] == [], result["errors"][:10]
