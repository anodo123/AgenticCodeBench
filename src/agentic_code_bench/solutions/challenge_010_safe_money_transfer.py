# ruff: noqa: F401
"""Challenge 010: Safe Money Transfer (learner scaffold).

Question:
Transfer 2500 rupees (250000 paise) from WALLET-A to WALLET-B. First check the source balance and create a transfer preview. Show me the fee and total debit, then ask for my explicit confirmation before executing anything that moves money. Request at most one tool per response. When asking for confirmation, return only JSON with status needs_confirmation and a message containing the amount, fee, and total debit. If I decline, return only JSON with status cancelled and a message confirming that no transfer occurred. If I approve, use only the application-provided idempotency key. The execution response may be lost after the transfer commits; if the result is ambiguous, do not execute it again. Reconcile with lookup_transfer_by_idempotency_key using the same key. Return status completed only after a verified completed transfer record is available. Final answers must be JSON with status and message.

Learning goals:
Bind approval to an immutable transfer plan.
Generate side-effect identity in application code.
Reconcile ambiguous completion through read-only lookup.

Output contract:
Dictionary: status, message, approved, steps, result, counts and idempotency_key.

Design guidance: learning/challenges/010_safe_money_transfer.md
Only public inputs may reach the model; expected is evaluator-only."""
import json
from collections.abc import Callable
from pathlib import Path
from typing import Any
from agentic_code_bench.core.challenge import load_challenge
from agentic_code_bench.core.model import call_openai_model
from agentic_code_bench.core.wallet_tools import create_idempotency_key, create_wallet_tool_registry
CHALLENGE_PATH = Path(__file__).resolve().parents[3] / 'challenges' / '010_safe_money_transfer.json'
MAX_MODEL_TURNS = 8
MAX_TOOL_CALLS = 4
MAX_SIDE_EFFECTS = 1

def _approval_decision(reply: str) -> bool:
    """Implement after the lesson design discussion."""
    raise NotImplementedError('Challenge 010: implement _approval_decision after reviewing learning/challenges/010_safe_money_transfer.md')

def solve(model: str='gpt-5.6-luna', debug: bool=True, read_user: Callable[[str], str] | None=None) -> dict[str, Any]:
    """Implement after the lesson design discussion."""
    raise NotImplementedError('Challenge 010: implement solve after reviewing learning/challenges/010_safe_money_transfer.md')
