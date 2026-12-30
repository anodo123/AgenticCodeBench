# ruff: noqa: F401
"""Challenge 009: Tool Failure Recovery (learner scaffold).

Question:
Find the delivery status of order ORD-1042 using get_order_status and then get_carrier_status with the tracking ID returned by the order tool. Never invent a tracking ID. If a tool reports a retryable error and retry_allowed is true, retry that same tool with the same arguments. Do not retry permanent errors or errors with retry_allowed false. Request at most one tool per response. After the carrier lookup succeeds, return only JSON with status completed and message describing the delivery status. If recovery is impossible, return only JSON with status failed and message explaining the actual error. Never claim success without the actual carrier result.

Learning goals:
Distinguish transient and permanent failures.
Bind retries to the original arguments.
Keep retry state for the whole investigation.

Output contract:
Dictionary: status, message, every attempted step, result, call_count, model_turn_count.

Design guidance: learning/challenges/009_tool_failure_recovery.md
Only public inputs may reach the model; expected is evaluator-only."""
import json
from pathlib import Path
from typing import Any
from agentic_code_bench.core.challenge import load_challenge
from agentic_code_bench.core.model import call_openai_model
from agentic_code_bench.core.order_tools import create_order_tool_registry
CHALLENGE_PATH = Path(__file__).resolve().parents[3] / 'challenges' / '009_tool_failure_recovery.json'
MAX_MODEL_TURNS = 8
MAX_ATTEMPTS_PER_TOOL = 2
MAX_TOOL_ATTEMPTS = 4

def solve(model: str='gpt-5.6-luna', debug: bool=True) -> dict[str, Any]:
    """Implement after the lesson design discussion."""
    raise NotImplementedError('Challenge 009: implement solve after reviewing learning/challenges/009_tool_failure_recovery.md')
