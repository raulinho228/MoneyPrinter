import json

from shortform_intel import retention, script

EXAMPLES = script.Path(__file__).resolve().parent.parent / "examples" / "scripts"


def rules_of(report):
    return {f.rule for f in report.flags}


def test_parse_timestamps_tags_markers_and_pause():
    s = script.parse_script(
        "TITLE: T\n---\n## hook\n[0:00] VISUAL: a | TEXT: b | VO: Hello there friend. {open:q}\n"
        "(pause 1)\n[0:05] CUT | VO: The answer is here. {payoff:q}\n"
    )
    assert s.timed and s.meta["title"] == "T"
    hook, pause, payoff = s.beats
    assert hook.section == "hook" and hook.visual == "a" and hook.text == "b" and hook.opens == ["q"]
    assert pause.pause and pause.start == 4.0 and pause.end == 5.0
    assert hook.end == 4.0
    assert payoff.cut and payoff.payoffs == ["q"] and "{" not in payoff.vo


def test_untimed_script_is_estimated():
    s = script.parse_plain_text("One two three four five six seven eight nine ten. Eleven twelve.")
    assert not s.timed and len(s.beats) == 2
    assert s.beats[0].end == script.Beat(index=0).start or s.beats[0].end > 3


def test_srt_and_whisper_json(tmp_path):
    srt = tmp_path / "a.srt"
    srt.write_text("1\n00:00:00,000 --> 00:00:02,500\nHello world\n\n2\n00:00:02,500 --> 00:00:05,000\nSecond line\n")
    s = script.load(srt)
    assert [b.vo for b in s.beats] == ["Hello world", "Second line"] and s.beats[1].end == 5.0
    js = tmp_path / "a.json"
    js.write_text(json.dumps({"segments": [{"start": 0, "end": 1.5, "text": " Hi"}], "language": "en"}))
    assert script.load(js).beats[0].vo == "Hi"


def test_weak_example_is_flagged():
    report = retention.analyze(script.load(EXAMPLES / "weak-version.txt"))
    found = rules_of(report)
    assert {"R02", "R12", "R19", "R16"} <= found
    assert report.estimates["hook"]["score"] < 4


def test_strong_example_has_no_high_flags():
    report = retention.analyze(script.load(EXAMPLES / "strong-version.txt"))
    assert not [f for f in report.flags if f.severity == "high"]
    assert report.stats["loops_opened"] == 2 and report.stats["payoffs"] == 1
    assert report.estimates["retention"]["score"] >= 7


def test_unpaid_loop_unreadable_text_early_cta_and_length():
    s = script.parse_script(
        "---\n[0:00] TEXT: This is a very long piece of on-screen text that nobody can read in time | "
        "VO: Follow me for more! {open:x}\n[0:01] VO: Something else entirely happens now.\n"
    )
    report = retention.analyze(s, platform_max=1)
    found = rules_of(report)
    assert {"R11", "R10", "R05", "R18"} <= found


def test_timeline_covers_duration():
    report = retention.analyze(script.load(EXAMPLES / "strong-version.txt"))
    assert len(report.seconds) >= int(report.duration)
    assert all(0 <= s.risk <= 1 for s in report.seconds)
