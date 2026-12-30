"""Credit-constrained, read-only diagnostic environment for Challenge 015.

All observations are sanitized local simulations. Service idempotency survives
response loss within an investigation; this is not a durable workflow engine.
"""

from copy import deepcopy
from threading import RLock
from typing import Any
from uuid import uuid4

INCIDENT_ID = "INC-015"
SNAPSHOT_ID = "SNAPSHOT-015-V1"
SCOPE = "checkout/payment-provider-A/india"
COSTS = {"traces": 3, "database": 2, "payment": 2, "inventory": 2, "flags": 1}
HYPOTHESES = {
    "traces": ["database", "payment", "inventory"],
    "database": ["database"],
    "payment": ["payment"],
    "inventory": ["inventory"],
    "flags": ["flags", "payment"],
}


def catalog() -> list[dict[str, Any]]:
    """Describe prospective evidence, without leaking diagnostic outcomes."""
    sources = {
        "traces": "sampled distributed spans: 20 failed checkout requests",
        "database": "database lock counters for checkout transactions",
        "payment": "complete provider counters, global and affected cohort",
        "inventory": "complete inventory counters for checkout requests",
        "flags": "signed flag history and matched checkout telemetry",
    }
    additions = {
        "traces": "Locate failed stages; sampled provider response codes.",
        "database": "Compare lock waits and blocked transactions with baseline.",
        "payment": "Provider counters, quotas, retries and cohort baseline.",
        "inventory": "Compare inventory errors and latency with baseline.",
        "flags": (
            "Before/after requests per checkout, retries, 429s and failures. "
            "Rate-control flag governs provider request pacing."
        ),
    }
    return [
        {
            "diagnostic": name,
            "cost": cost,
            "hypotheses": HYPOTHESES[name],
            "source": sources[name],
            "adds": additions[name],
            "scope": SCOPE,
            "window": "incident 10:00-10:15 UTC; baseline 09:30-09:45 UTC",
            "freshness": "immutable incident snapshot; no live refresh",
            "operational_risk": "read-only; no production mutations",
        }
        for name, cost in COSTS.items()
    ]


def _evidence(name: str) -> dict[str, Any]:
    data: dict[str, Any] = {
        "traces": {
            "sample_size": 20,
            "payment_429_failures": 18,
            "database_and_inventory_spans": "within baseline",
            "limitation": "failure-biased sample cannot estimate overall prevalence",
        },
        "database": {
            "baseline_lock_wait_ms": 4,
            "incident_lock_wait_ms": 4,
            "blocked_transactions": 0,
        },
        "inventory": {
            "baseline_error_percent": 0.2,
            "incident_error_percent": 0.2,
            "baseline_p95_ms": 80,
            "incident_p95_ms": 81,
        },
        "payment": {
            "global_429_percent": {"baseline": 0.2, "incident": 0.2},
            "global_scope": "all merchants and regions; affected cohort is small",
            "affected_cohort": {
                "scope": SCOPE,
                "baseline_429_percent": 0.1,
                "incident_429_percent": 18,
                "quota_utilization_percent": 140,
                "requests_per_checkout": 2.8,
                "baseline_requests_per_checkout": 1.1,
            },
            "coverage": "100% provider counters aligned with checkout outcomes",
            "checkout_failures_with_provider_429_percent": 96,
        },
        "flags": {
            "flag": "payment_request_rate_control",
            "before": True,
            "after": False,
            "changed_at": "09:59 UTC",
            "change_source": "signed configuration audit",
            "matched_scope": SCOPE,
            "checkout_volume_change_percent": 1,
            "before_after": {
                "requests_per_checkout": [1.1, 2.8],
                "retries_per_checkout": [0.1, 1.8],
                "provider_429_percent": [0.1, 18],
                "checkout_failure_percent": [0.5, 18],
            },
            "coverage": "complete matched windows; same provider, flow and region",
            "limitation": "observational; restoration and recovery unverified",
        },
    }
    return {
        "evidence_ref": f"EV-015-{name}",
        "incident_id": INCIDENT_ID,
        "snapshot_id": SNAPSHOT_ID,
        "scope": SCOPE,
        "measurements": data[name],
    }


class DiagnosticService:
    """Service-owned idempotent operations; never charges twice for a key."""

    def __init__(self) -> None:
        self.operations: dict[str, dict[str, Any]] = {}
        self.charged = 0
        self.lose_next_response = False

    def execute(self, key: str, diagnostic: str) -> dict[str, Any]:
        if key in self.operations:
            operation = self.operations[key]
            if operation["diagnostic"] != diagnostic:
                raise ValueError("Idempotency key is bound to another diagnostic")
        else:
            operation = {"diagnostic": diagnostic, "result": _evidence(diagnostic)}
            self.operations[key] = operation
            self.charged += COSTS[diagnostic]
        if self.lose_next_response:
            self.lose_next_response = False
            raise TimeoutError("Response lost; operation may have committed")
        return deepcopy(operation["result"])


class Investigation:
    """One application-owned snapshot, atomic ledger and evidence store."""

    def __init__(self, service: DiagnosticService | None = None) -> None:
        self.service = service or DiagnosticService()
        self.available = 6
        self.reserved = 0
        self.spent = 0
        self._lock = RLock()
        self._operations: dict[str, dict[str, Any]] = {}
        self._evidence: dict[str, dict[str, Any]] = {}

    def ledger(self) -> dict[str, int]:
        with self._lock:
            return {
                "limit": 6,
                "available": self.available,
                "reserved": self.reserved,
                "spent": self.spent,
            }

    def run(self, diagnostic: str) -> dict[str, Any]:
        with self._lock:
            if diagnostic not in COSTS:
                return {
                    "status": "blocked",
                    "reason": "unknown diagnostic",
                    "ledger": self.ledger(),
                }
            operation = self._operations.get(diagnostic)
            if operation and operation["status"] == "completed":
                return {
                    "status": "cached",
                    "result": deepcopy(self._evidence[diagnostic]),
                    "ledger": self.ledger(),
                }
            if operation is None:
                cost = COSTS[diagnostic]
                if cost > self.available:
                    return {
                        "status": "blocked",
                        "reason": "insufficient credits",
                        "cost": cost,
                        "ledger": self.ledger(),
                    }
                self.available -= cost
                self.reserved += cost
                operation = {
                    "key": str(uuid4()),
                    "status": "reserved",
                    "cost": cost,
                    "identity": [INCIDENT_ID, SNAPSHOT_ID, diagnostic, SCOPE],
                }
                self._operations[diagnostic] = operation
            try:
                result = self.service.execute(operation["key"], diagnostic)
            except TimeoutError:
                return {
                    "status": "pending",
                    "reason": "repeat same diagnostic to reconcile at no extra charge",
                    "ledger": self.ledger(),
                }
            operation["status"] = "completed"
            self.reserved -= operation["cost"]
            self.spent += operation["cost"]
            self._evidence[diagnostic] = result
            return {
                "status": "completed",
                "result": deepcopy(result),
                "ledger": self.ledger(),
            }

    def assessment(self) -> dict[str, Any]:
        """Policy derives claim boundaries from actual trusted measurements."""
        with self._lock:
            states: dict[str, Any] = {
                name: {"state": "unresolved", "evidence_refs": []}
                for name in ("database", "payment", "inventory", "flags")
            }
            for name, evidence in self._evidence.items():
                ref = evidence["evidence_ref"]
                if name in {"database", "inventory"}:
                    states[name] = {"state": "contradicted", "evidence_refs": [ref]}
                elif name == "traces":
                    states["payment"] = {"state": "suspected", "evidence_refs": [ref]}
            if "payment" in self._evidence:
                states["payment"] = {
                    "state": "supported",
                    "evidence_refs": ["EV-015-payment"],
                    "finding": "provider throttling contributes to checkout failures",
                }
            if "flags" in self._evidence:
                states["flags"] = {
                    "state": "supported",
                    "evidence_refs": ["EV-015-flags"],
                    "finding": (
                        "rate-control change is a supported contributor; "
                        "causation and recovery unverified"
                    ),
                }
            supported = any(item["state"] == "supported" for item in states.values())
            return {
                "status": "supported" if supported else "inconclusive",
                "causation_established": False,
                "recovery_verified": False,
                "hypotheses": states,
                "ledger": self.ledger(),
                "evidence": deepcopy(list(self._evidence.values())),
                "operations": deepcopy(list(self._operations.values())),
                "limitations": [
                    "No remediation or verified recovery",
                    "Unmeasured hypotheses remain unresolved",
                ],
            }
