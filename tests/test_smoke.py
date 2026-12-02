"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import taskloom_2


def test_version_is_set() -> None:
    assert taskloom_2.__version__
