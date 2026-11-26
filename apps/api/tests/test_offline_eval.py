from app.eval.offline import run_offline_eval


def test_offline_gold_set_keeps_quotes_and_reports_mae() -> None:
    summary = run_offline_eval()
    assert summary["samples"] >= 16
    assert summary["schema_valid_rate"] == 1.0
    assert summary["must_quotes_present_rate"] == 1.0
    assert summary["invented_quotes_dropped_rate"] == 1.0
    assert summary["mock_vs_human_mae"] is not None
    assert summary["human_labelled"] == summary["samples"]
