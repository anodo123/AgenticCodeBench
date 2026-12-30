# ruff: noqa: F401
"""Challenge 004: Dependent Tool Calls (learner scaffold).

Question:
First calculate the area of a rectangle with width 8 units and height 5 units. Wait for that tool result. Then calculate 10 percent of the returned area. Do not calculate the percentage yourself, and do not request both tool calls at once.

Learning goals:
Return function_call_output with the matching call_id.
Preserve previous_response_id.
Use actual intermediate results.

Output contract:
Dictionary: ordered steps with tool/arguments/result, and call_count.

Design guidance: learning/challenges/004_dependent_tool_calls.md
Only public inputs may reach the model; expected is evaluator-only."""
import json
from pathlib import Path
from typing import Any
from agentic_code_bench.core.challenge import load_challenge
from agentic_code_bench.core.model import call_openai_model as call_openai_model
from agentic_code_bench.core.tools import TOOL_REGISTRY
CHALLENGE_PATH = Path(__file__).resolve().parents[3] / 'challenges' / '004_dependent_tool_calls.json'

def solve(model: str='gpt-5.6-luna') -> dict[str, Any]:
    """Implement after the lesson design discussion."""
    raise NotImplementedError('Challenge 004: implement solve after reviewing learning/challenges/004_dependent_tool_calls.md')
