"""Data models for log records."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class LogRecord:
    """A single log line with its cleaned text, timestamp, and cluster assignment."""

    raw_text: str
    cleaned_text: str
    timestamp: float | None = None
    cluster_id: int | None = None