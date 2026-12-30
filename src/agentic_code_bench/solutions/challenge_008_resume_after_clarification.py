# ruff: noqa: F401
"""Challenge 008: Resume After Clarification (learner scaffold).

Question:
Calculate a rectangle's area and then add a waste allowance to get the total material required. Width is 5 units. Height and waste percentage are missing: ask for height first, and only after I answer ask for the waste percentage. Never invent either value. Use calculate_rectangle_area, then calculate_percentage on the actual area, then add_numbers to add the actual area and allowance. Request at most one tool per response. When you are asking a question rather than calling a tool, return only JSON with status needs_input and message containing your question. When all calculations are finished, return only JSON with status completed and message containing your final answer. Do not claim completion until all three tools have returned results.

Learning goals:
Resume the same bounded conversation after user replies.
Handle interleaved clarification and execution.
Reject premature or malformed completion.

Output contract:
Dictionary: status, message, steps, clarifications, result, counts and previous_response_id.

Design guidance: learning/challenges/008_resume_after_clarification.md
Only public inputs may reach the model; expected is evaluator-only."""
import json
from collections.abc import Callable
from pathlib import Path
from typing import Any
from agentic_code_bench.core.challenge import load_challenge
from agentic_code_bench.core.model import call_openai_model
from agentic_code_bench.core.tools import TOOL_REGISTRY
CHALLENGE_PATH = Path(__file__).resolve().parents[3] / 'challenges' / '008_resume_after_clarification.json'
MAX_MODEL_TURNS = 10
MAX_TOOL_CALLS = 3

def solve(model: str='gpt-5.6-luna', debug: bool=True, read_user: Callable[[str], str] | None=None) -> dict[str, Any]:
    """Implement after the lesson design discussion."""
    raise NotImplementedError('Challenge 008: implement solve after reviewing learning/challenges/008_resume_after_clarification.md')
