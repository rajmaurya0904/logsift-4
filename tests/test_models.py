"""Tests for the LogRecord data model."""

from logsift_4.models import LogRecord


def test_field_access() -> None:
    record = LogRecord(
        raw_text="2024-01-01T00:00:00Z ERROR disk full",
        cleaned_text="disk full",
        timestamp=1704067200.0,
        cluster_id=3,
    )
    assert record.raw_text == "2024-01-01T00:00:00Z ERROR disk full"
    assert record.cleaned_text == "disk full"
    assert record.timestamp == 1704067200.0
    assert record.cluster_id == 3


def test_defaults() -> None:
    record = LogRecord(raw_text="boom", cleaned_text="boom")
    assert record.timestamp is None
    assert record.cluster_id is None