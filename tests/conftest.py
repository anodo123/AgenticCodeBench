"""Opt in to real-model tests in the learner edition."""

import re

import pytest


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption("--run-live", action="store_true", default=False,
                     help="Allow billable real-model evaluations")


def pytest_configure(config: pytest.Config) -> None:
    config.addinivalue_line("markers", "live_agent: calls a real billable model")


def pytest_collection_modifyitems(
    config: pytest.Config, items: list[pytest.Item]
) -> None:
    for item in items:
        match = re.search(r"test_challenge_(\d{3})_", item.nodeid)
        early_live = match is not None and 1 <= int(match.group(1)) <= 7
        live = (early_live or "live_agent" in item.name
                or item.get_closest_marker("live_agent"))
        if live and not config.getoption("--run-live"):
            item.add_marker(pytest.mark.skip(
                reason="Real-model test: opt in with --run-live"))
