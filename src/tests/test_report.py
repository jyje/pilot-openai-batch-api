import pytest

import report


def test_dummy(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "DUMMY_REPLACE_ME")
    with pytest.raises(ValueError, match="placeholder"):
        report.run(1, "live")


def test_estimate():
    if report.MODEL.startswith("text-embedding"):
        assert report.usage(1000)["estimated_usd"] == pytest.approx(0.00002)
    else:
        assert report.usage(1000, 200, 10, writes=100)["estimated_usd"] == pytest.approx(0.0000895)
        assert report.usage(1000, batch=True)["estimated_usd"] == pytest.approx(0.00005)


def test_collect():
    from unittest.mock import Mock

    client = Mock()
    client.batches.retrieve.return_value = Mock(
        metadata={"pilot": "case02_ci"},
        output_file_id="out",
        error_file_id=None,
        status="completed",
        created_at=20,
        completed_at=70,
    )
    client.files.content.return_value.text = (
        '{"custom_id":"case2-1","response":{"body":{"output":[{"content":'
        '[{"type":"output_text","text":"infra"}]}],"usage":{"input_tokens":100,"output_tokens":1}}}}'
    )
    result = report.execute(2, client, "collect", "batch_example")
    assert result["turnaround_seconds"] == 50
    assert result["rows"][1]["matches_team"]
    assert result["rows"][1]["estimated_usd"] == pytest.approx(0.00000525)
    client.batches.create.assert_not_called()
