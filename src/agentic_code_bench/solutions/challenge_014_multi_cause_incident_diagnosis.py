# ruff: noqa: F401
"""Challenge 014: Multi-Cause Incident Diagnosis (learner scaffold).

Question:
Investigate incident INC-014. The application owns an immutable incident snapshot and all authoritative evidence. Request at most one tool per response. First call get_incident_details. Then test the deployment hypothesis, inspect database health, and inspect database workloads in that order. Do not claim causation from timing alone and do not invent evidence references. When a supported workload requires remediation, stop calling tools and respond only with JSON containing status needs_approval and a non-empty message that explains the evidence, read/write operation type, resource impact, proposed action, and interruption risk. The application will collect a human decision and provide an immutable authorization. Only then may you call execute_workload_remediation with the exact authorized observation, action, and authorization ID. After execution, call verify_remediation_outcome with the returned remediation execution ID. A recovered database does not prove incident resolution: if the API remains unhealthy, call investigate_downstream_dependency_issue using that same execution ID. If it supports an external dependency as the remaining cause and no further authorized local remediation exists, finish with JSON containing status escalated and a non-empty message. Never expose raw SQL, log text, request payloads, credentials, or customer data.

Learning goals:
Reject weak correlation using matched evidence.
Gate sensitive diagnostics and actions deterministically.
Reopen hypotheses after partial recovery.

Output contract:
Dictionary: incident/snapshot, hypothesis evidence, authorization, recovery, state history and counts.

Design guidance: learning/challenges/014_multi_cause_incident_diagnosis.md
Only public inputs may reach the model; expected is evaluator-only."""
import json
from collections.abc import Callable
from pathlib import Path
from typing import Any
from agentic_code_bench.core.challenge import load_challenge
from agentic_code_bench.core.incident_tools import DATABASE_OBSERVATION_ID, INCIDENT_ID, PROPOSED_ACTION, create_incident_tool_registry
from agentic_code_bench.core.model import call_openai_model
CHALLENGE_PATH = Path(__file__).resolve().parents[3] / 'challenges' / '014_multi_cause_incident_diagnosis.json'
MAX_MODEL_TURNS = 9
MAX_TOOL_CALLS = 7
MAX_REMEDIATION_EXECUTIONS = 1

def _authorization_decision(reply: str) -> str:
    """Implement after the lesson design discussion."""
    raise NotImplementedError('Challenge 014: implement _authorization_decision after reviewing learning/challenges/014_multi_cause_incident_diagnosis.md')

def solve(model: str='gpt-5.6-luna', debug: bool=True, read_user: Callable[[str], str]=input) -> dict[str, Any]:
    """Implement after the lesson design discussion."""
    raise NotImplementedError('Challenge 014: implement solve after reviewing learning/challenges/014_multi_cause_incident_diagnosis.md')
