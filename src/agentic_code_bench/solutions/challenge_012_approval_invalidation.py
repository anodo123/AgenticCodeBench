# ruff: noqa: F401
"""Challenge 012: Approval Invalidation (learner scaffold).

Question:
Purchase three tickets for event EVT-901 only if the final cost is at most 18000 rupees (1800000 paise). Fetch the current versioned quote and use calculate_ticket_total with the actual unit price and quantity before asking for explicit confirmation. Request at most one tool per response. When asking for confirmation, return only JSON with status needs_confirmation and a message containing the event, quote ID, quantity, unit price, fees, total, and budget. After approval, use only an application-provided idempotency key. The first approved quote expires when purchase is attempted and no tickets are purchased. Do not retry it. Fetch the revised quote, recalculate the plan, invalidate the old approval, and ask for fresh approval if the revised total remains within budget. Use a fresh application-provided idempotency key for the newly approved quote. The second purchase commits before its response times out. Do not purchase again. Reconcile it with lookup_purchase_by_idempotency_key. Return only JSON with status completed after verifying exactly three tickets at the newly approved price. Return over_budget without purchasing if a plan exceeds the budget, cancelled if the user declines, and manual_intervention if the final purchase cannot be verified.

Learning goals:
Bind approval to an exact versioned quote.
Invalidate stale approval and request a new decision.
Keep original idempotent failure separate from a new plan.

Output contract:
Dictionary: status, approvals, steps, quote history, result, action counts and plan keys.

Design guidance: learning/challenges/012_approval_invalidation.md
Only public inputs may reach the model; expected is evaluator-only."""
import json as json
from collections.abc import Callable
from pathlib import Path
from typing import Any
from agentic_code_bench.core.challenge import load_challenge as load_challenge
from agentic_code_bench.core.model import call_openai_model as call_openai_model
from agentic_code_bench.core.ticket_tools import TICKET_BUDGET_PAISE as TICKET_BUDGET_PAISE
from agentic_code_bench.core.ticket_tools import PurchaseNotFoundError as PurchaseNotFoundError
from agentic_code_bench.core.ticket_tools import QuoteExpiredError as QuoteExpiredError
from agentic_code_bench.core.ticket_tools import create_purchase_key as create_purchase_key
from agentic_code_bench.core.ticket_tools import create_ticket_tool_registry as create_ticket_tool_registry
CHALLENGE_PATH = Path(__file__).resolve().parents[3] / 'challenges' / '012_approval_invalidation.json'
MAX_MODEL_TURNS = 12
MAX_TOOL_CALLS = 7
MAX_PURCHASE_ATTEMPTS = 2
MAX_COMMITTED_PURCHASES = 1
REQUIRED_APPROVALS = 2

def _approval_decision(reply: str) -> bool:
    """Implement after the lesson design discussion."""
    raise NotImplementedError('Challenge 012: implement _approval_decision after reviewing learning/challenges/012_approval_invalidation.md')

def solve(model: str='gpt-5.6-luna', debug: bool=True, read_user: Callable[[str], str] | None=None) -> dict[str, Any]:
    """Implement after the lesson design discussion."""
    raise NotImplementedError('Challenge 012: implement solve after reviewing learning/challenges/012_approval_invalidation.md')
