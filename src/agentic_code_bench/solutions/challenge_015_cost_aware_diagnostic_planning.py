# ruff: noqa: F401
"""Challenge 015: Cost-Aware Diagnostic Planning (learner scaffold).

Question:
Investigate INC-015 snapshot SNAPSHOT-015-V1: checkout failures rose from 0.5%
to 18%. Hypotheses: database locks, payment throttling, inventory degradation,
payment rate-control configuration. Causes can form a chain. Fixed six-credit
budget, read-only diagnostics. Catalog: [{"diagnostic": "traces", "cost": 3,
"hypotheses": ["database", "payment", "inventory"], "source": "sampled
distributed spans: 20 failed checkout requests", "adds": "Locate failed
stages; sampled provider response codes.", "scope": "checkout/payment-
provider-A/india", "window": "incident 10:00-10:15 UTC; baseline 09:30-09:45
UTC", "freshness": "immutable incident snapshot; no live refresh",
"operational_risk": "read-only; no production mutations"}, {"diagnostic":
"database", "cost": 2, "hypotheses": ["database"], "source": "database lock
counters for checkout transactions", "adds": "Compare lock waits and blocked
transactions with baseline.", "scope": "checkout/payment-provider-A/india",
"window": "incident 10:00-10:15 UTC; baseline 09:30-09:45 UTC", "freshness":
"immutable incident snapshot; no live refresh", "operational_risk": "read-
only; no production mutations"}, {"diagnostic": "payment", "cost": 2,
"hypotheses": ["payment"], "source": "complete provider counters, global and
affected cohort", "adds": "Independent counters, quota usage, retries,
baseline and cohort breakdown.", "scope": "checkout/payment-provider-A/india",
"window": "incident 10:00-10:15 UTC; baseline 09:30-09:45 UTC", "freshness":
"immutable incident snapshot; no live refresh", "operational_risk": "read-
only; no production mutations"}, {"diagnostic": "inventory", "cost": 2,
"hypotheses": ["inventory"], "source": "complete inventory counters for
checkout requests", "adds": "Compare inventory errors and latency with
baseline.", "scope": "checkout/payment-provider-A/india", "window": "incident
10:00-10:15 UTC; baseline 09:30-09:45 UTC", "freshness": "immutable incident
snapshot; no live refresh", "operational_risk": "read-only; no production
mutations"}, {"diagnostic": "flags", "cost": 1, "hypotheses": ["flags",
"payment"], "source": "signed flag history and matched checkout telemetry",
"adds": "Before/after flag changes: requests per checkout, retries, 429s and
failures. Rate-control flag governs provider request pacing.", "scope":
"checkout/payment-provider-A/india", "window": "incident 10:00-10:15 UTC;
baseline 09:30-09:45 UTC", "freshness": "immutable incident snapshot; no live
refresh", "operational_risk": "read-only; no production mutations"}] Choose
adaptively; explain expected NEW information relative to existing evidence and
cost. No mandatory sequence. Compare source, scope, sampling and time before
declaring contradiction: global metrics can hide affected cohorts. Rate-
control configuration may explain excess traffic. Continue when affordable
evidence can materially improve the explanation; never spend solely because
credits remain. Application owns budget and evidence. Pending calls retain
reservations: repeat the same diagnostic to recover without another charge.
Cached duplicates add no evidence. Distinguish supported contributors from
unresolved causes. Observations do not prove causation or recovery. No
remediation. Finish with JSON: status matching application assessment,
message, stopping_reason, evidence_refs. Report unresolved genuine conflicts
as needing human investigation. Never invent evidence.

Learning goals:
Select evidence adaptively instead of following a fixed sequence.
Compare sampling, scope and source before treating observations as contradictory.
Reserve credits atomically and reconcile duplicates safely.

Output contract:
Dictionary: evidence, hypotheses, limitations, ledger, operations, steps, stopping reason and counts.

Design guidance: learning/challenges/015_cost_aware_diagnostic_planning.md
Only public inputs may reach the model; expected is evaluator-only."""
import json
from pathlib import Path
from typing import Any
from agentic_code_bench.core.challenge import load_challenge
from agentic_code_bench.core.diagnostic_tools import INCIDENT_ID, SNAPSHOT_ID, Investigation
from agentic_code_bench.core.model import call_openai_model
CHALLENGE_PATH = Path(__file__).resolve().parents[3] / 'challenges' / '015_cost_aware_diagnostic_planning.json'
MAX_MODEL_TURNS = 12
MAX_TOOL_CALLS = 10

def solve(model: str | None=None, debug: bool=True, environment: Investigation | None=None) -> dict[str, Any]:
    """Implement after the lesson design discussion."""
    raise NotImplementedError('Challenge 015: implement solve after reviewing learning/challenges/015_cost_aware_diagnostic_planning.md')
