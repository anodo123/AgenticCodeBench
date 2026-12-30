# ruff: noqa: F401
"""Challenge 002: Tool Selection (learner scaffold).

Question:
Find the area of a rectangle with width 8 units and height 5 units.

Learning goals:
Distinguish global registry from per-challenge exposure.
Record actual tool, arguments and result.
Enforce the single-call contract.

Output contract:
Dictionary: tool, arguments, result, call_count.

Design guidance: learning/challenges/002_tool_selection.md
Only public inputs may reach the model; expected is evaluator-only."""
from pathlib import Path
from typing import Any
from agentic_code_bench.core.challenge import load_challenge
from agentic_code_bench.core.challenge import load_challenge
from agentic_code_bench.core.model import call_openai_model
from agentic_code_bench.core.tool_execution import execute_tool_call
import json
from agentic_code_bench.core.tools import TOOL_REGISTRY

def format_output(value: Any) -> Any:
    """Implement after the lesson design discussion."""
    raise NotImplementedError('Challenge 002: implement format_output after reviewing learning/challenges/002_tool_selection.md')
CHALLENGE_PATH = Path(__file__).resolve().parents[3] / 'challenges' / '002_tool_selection.json'

def solve(model: str='gpt-5.6-luna') -> dict[str, Any]:
    """Implement after the lesson design discussion."""
    raise NotImplementedError('Challenge 002: implement solve after reviewing learning/challenges/002_tool_selection.md')
