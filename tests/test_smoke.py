"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import logsift_4


def test_version_is_set() -> None:
    assert logsift_4.__version__
