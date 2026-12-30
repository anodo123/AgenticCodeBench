# ruff: noqa: F401
"""Challenge 011: Saga Rollback (learner scaffold).

Question:
Book flight F-204 and hotel H-88 for two nights, but only if the combined price is at most 30000 rupees (3000000 paise). Fetch the actual flight price and hotel nightly price. Use calculate_hotel_stay_total with the quoted nightly price and requested nights, then calculate the trip total from the actual flight and hotel totals before asking for my explicit confirmation. Request at most one tool per response. When asking for confirmation, return only JSON with status needs_confirmation and a message containing the flight price, hotel price, total price, and budget. If I decline, return only JSON with status cancelled and confirm that no booking was attempted. After approval, use only the separate application-provided idempotency keys for the flight reservation, hotel reservation, and flight cancellation. If one reservation succeeds and the next fails permanently, do not retry the permanent failure. Compensate every successful booking in reverse order. A cancellation response may be lost after cancellation commits; do not cancel again. Reconcile it with lookup_flight_booking. Return only JSON with status rolled_back after proving that no partial booking remains. Return status manual_intervention if rollback cannot be verified. Never return completed unless both reservations actually succeed.

Learning goals:
Maintain a record of completed forward actions.
Compensate in reverse order after failure.
Verify compensation independently of its response.

Output contract:
Dictionary: status, message, approved, steps, quote, result, action counts and separate keys.

Design guidance: learning/challenges/011_saga_rollback.md
Only public inputs may reach the model; expected is evaluator-only."""
import json
from collections.abc import Callable
from pathlib import Path
from typing import Any
from agentic_code_bench.core.challenge import load_challenge
from agentic_code_bench.core.model import call_openai_model
from agentic_code_bench.core.trip_tools import TRIP_BUDGET_PAISE, BookingNotFoundError, RoomUnavailableError, create_action_key, create_trip_tool_registry
CHALLENGE_PATH = Path(__file__).resolve().parents[3] / 'challenges' / '011_saga_rollback.json'
MAX_MODEL_TURNS = 12
MAX_TOOL_CALLS = 8
MAX_FORWARD_ACTIONS = 2
MAX_COMPENSATIONS = 1

def _approval_decision(reply: str) -> bool:
    """Implement after the lesson design discussion."""
    raise NotImplementedError('Challenge 011: implement _approval_decision after reviewing learning/challenges/011_saga_rollback.md')

def solve(model: str='gpt-5.6-luna', debug: bool=True, read_user: Callable[[str], str] | None=None) -> dict[str, Any]:
    """Implement after the lesson design discussion."""
    raise NotImplementedError('Challenge 011: implement solve after reviewing learning/challenges/011_saga_rollback.md')
