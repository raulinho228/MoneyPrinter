import pytest

from shortform_intel import scoring


def card(**overrides):
    scores = {c["id"]: 8 for c in scoring.load_model()["criteria"]}
    scores.update(overrides)
    return {"title": "t", "scores": scores}


def test_weights_normalise_to_100_for_every_profile():
    model = scoring.load_model()
    for profile in (k for k in model["profiles"] if not k.startswith("_")):
        weights = scoring._weights(model, profile)
        assert abs(sum(weights.values()) - 100) < 1e-6


def test_uniform_scores_give_that_score():
    result = scoring.score(card())
    assert result.overall == pytest.approx(8.0)
    assert not result.caps and not result.red_flags


def test_weak_critical_criterion_caps_total():
    result = scoring.score(card(hook=2))
    assert result.overall <= 2 + 2.5 + 1e-9
    assert any("Hook strength" in c for c in result.caps)
    assert result.improvements[0]["criterion"] == "hook"


def test_any_weak_criterion_is_capped_and_flagged():
    result = scoring.score(card(audio=1))
    assert result.overall <= 1 + 4.0 + 1e-9
    assert any("Audio" in f for f in result.red_flags)


def test_originality_gate():
    assert scoring.score(card(originality=2)).gates


def test_compare_calls_ties():
    a = scoring.score({"title": "A", "scores": card()["scores"]})
    b = scoring.score({"title": "B", "scores": card(audio=7)["scores"]})
    verdict = scoring.compare([a, b])["verdict"]
    assert "effectively tied" in verdict


def test_text_scorecard_and_estimates():
    parsed = scoring.parse_scorecard_text("title: X\nhook: 7 # specific\nclarity: 6\n")
    assert parsed["scores"]["hook"] == {"score": 7.0, "why": "specific"}
    result = scoring.score(parsed, estimates={"pacing": {"score": 5, "why": "est"}})
    ids = {c.id: c for c in result.criteria}
    assert ids["pacing"].estimated and not ids["hook"].estimated
    assert "first_frame" in result.missing


def test_out_of_range_score_rejected():
    with pytest.raises(ValueError):
        scoring.score(card(hook=11))


def test_blank_entries_count_as_missing():
    result = scoring.score({"scores": {"hook": {"score": None, "why": "q"}, "clarity": 7}})
    assert "hook" in result.missing and result.overall == pytest.approx(7.0)


def test_compare_reports_ties_per_criterion():
    a = scoring.score({"title": "A", "scores": card(hook=9)["scores"]})
    b = scoring.score({"title": "B", "scores": card()["scores"]})
    winners = scoring.compare([a, b])["criterion_winners"]
    assert winners["hook"] == "A" and winners["clarity"].startswith("tie")
