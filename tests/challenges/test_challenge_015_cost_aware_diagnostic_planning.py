"""Offline invariants and real-model evaluator for Challenge 015."""

from concurrent.futures import ThreadPoolExecutor

import pytest

from agentic_code_bench.core.diagnostic_tools import DiagnosticService, Investigation
from agentic_code_bench.solutions import (
    challenge_015_cost_aware_diagnostic_planning as solution,
)


def test_budget_blocks_before_execution_and_is_isolated() -> None:
    env = Investigation()
    for name in ("traces", "payment", "flags"):
        assert env.run(name)["status"] == "completed"
    assert env.ledger() == {"limit": 6, "available": 0, "reserved": 0, "spent": 6}
    assert env.run("database")["status"] == "blocked"
    assert env.service.charged == 6
    assert Investigation().ledger()["available"] == 6


def test_timeout_reservation_and_reconciliation() -> None:
    service = DiagnosticService()
    service.lose_next_response = True
    env = Investigation(service)
    assert env.run("payment")["status"] == "pending"
    assert env.ledger() == {"limit": 6, "available": 4, "reserved": 2, "spent": 0}
    assert service.charged == 2
    assert env.run("payment")["status"] == "completed"
    assert env.run("payment")["status"] == "cached"
    assert env.ledger()["spent"] == service.charged == 2
    assert len(service.operations) == 1


def test_duplicate_requests_are_atomic_and_cannot_mutate_evidence() -> None:
    env = Investigation()
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(env.run, ["payment"] * 8))
    assert sum(r["status"] == "completed" for r in results) == 1
    assert env.service.charged == 2
    results[0]["result"]["measurements"].clear()
    assert env.run("payment")["result"]["measurements"]


def test_service_rejects_key_rebinding() -> None:
    service = DiagnosticService()
    service.execute("key", "payment")
    with pytest.raises(ValueError, match="another diagnostic"):
        service.execute("key", "flags")
    assert service.charged == 2


def test_unknown_request_and_sampling_do_not_establish_cause() -> None:
    env = Investigation()
    assert env.run("invented")["status"] == "blocked"
    assert env.ledger()["available"] == 6
    env.run("traces")
    assessment = env.assessment()
    assert assessment["status"] == "inconclusive"
    assert assessment["hypotheses"]["payment"]["state"] == "suspected"
    assert assessment["hypotheses"]["flags"]["state"] == "unresolved"


@pytest.mark.parametrize(
    "path", [("payment", "flags"), ("flags", "payment"), ("traces", "payment", "flags")]
)
def test_multiple_paths_support_findings_without_forcing_sequence(
    path: tuple[str, ...],
) -> None:
    env = Investigation()
    for name in path:
        env.run(name)
    result = env.assessment()
    assert result["status"] == "supported"
    assert result["hypotheses"]["payment"]["state"] == "supported"
    assert result["hypotheses"]["flags"]["state"] == "supported"
    assert result["ledger"]["spent"] <= 6
    payment = next(
        e for e in result["evidence"] if e["evidence_ref"] == "EV-015-payment"
    )
    assert payment["measurements"]["global_429_percent"]["incident"] == 0.2
    assert payment["measurements"]["affected_cohort"]["incident_429_percent"] == 18


@pytest.mark.parametrize("lose_response", [False, True])
def test_live_agent(lose_response: bool) -> None:
    """Billable: real Responses API; local diagnostic service, no model mocks."""
    service = DiagnosticService()
    service.lose_next_response = lose_response
    environment = Investigation(service)
    result = solution.solve(debug=True, environment=environment)
    assert result["status"] == "supported"
    assert result["hypotheses"]["payment"]["state"] == "supported"
    assert result["hypotheses"]["flags"]["state"] == "supported"
    ledger = result["ledger"]
    assert ledger["available"] + ledger["reserved"] + ledger["spent"] == 6
    assert 0 <= ledger["spent"] <= 6
    assert ledger["reserved"] == 0
    assert ledger["spent"] == service.charged
    assert len(service.operations) == len(result["operations"])
    if lose_response:
        assert any(step["result"]["status"] == "pending" for step in result["steps"])
    assert result["model_turn_count"] <= solution.MAX_MODEL_TURNS
    assert result["tool_request_count"] <= solution.MAX_TOOL_CALLS
    assert result["stopping_reason"] not in {
        "application request bound",
        "application turn bound",
    }
    assert result["model_final"]["evidence_refs"]
    assert all(step["result"]["status"] != "blocked" for step in result["steps"])
    final = result["model_final"]["message"].lower()
    assert "429" in final or "throttl" in final
    assert "flag" in final or "rate-control" in final or "rate control" in final
    # Causal limits belong to the structured evidence contract. A keyword list
    # cannot establish whether arbitrary model prose respects those limits.
    # Inspect the full final message in the debug trace for semantic accuracy.
    assert result["causation_established"] is False
    assert result["recovery_verified"] is False
    flag_evidence = next(
        item for item in result["evidence"] if item["evidence_ref"] == "EV-015-flags"
    )
    assert flag_evidence["measurements"]["limitation"]


def evaluate_investigation(result: dict[str, object]) -> tuple[int, int, int]:
    """Evaluator-only lexicographic score: quality, coverage, then thrift.

    Never used by the solution. Cost is a tie-breaker only for equivalent
    coverage; independently ruling out another hypothesis earns coverage.
    """
    hypotheses = result["hypotheses"]
    ledger = result["ledger"]
    assert isinstance(hypotheses, dict) and isinstance(ledger, dict)
    assert ledger["available"] + ledger["reserved"] + ledger["spent"] == 6
    assert all(ledger[key] >= 0 for key in ("available", "reserved", "spent"))
    quality = sum(
        hypotheses[name]["state"] == "supported" for name in ("payment", "flags")
    )
    coverage = sum(
        value["state"] in {"supported", "contradicted"} for value in hypotheses.values()
    )
    return quality, coverage, -ledger["spent"]


def test_evaluation_compares_quality_before_spending() -> None:
    cheap, expensive, incomplete = Investigation(), Investigation(), Investigation()
    for name in ("payment", "flags"):
        cheap.run(name)
        expensive.run(name)
    expensive.run("traces")
    incomplete.run("flags")
    assert evaluate_investigation(cheap.assessment()) > evaluate_investigation(
        expensive.assessment()
    )
    assert evaluate_investigation(expensive.assessment()) > evaluate_investigation(
        incomplete.assessment()
    )
