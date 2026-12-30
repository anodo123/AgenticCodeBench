# ruff: noqa: F401
"""Challenge 001: Single Tool (learner scaffold).

Question:
Find the area of a triangle with a base of 10 units and height of 5 units.

Learning goals:
Separate schema availability from an actual function call.
Dispatch and execute returned arguments locally.
Return the required numeric type from real execution.

Output contract:
Exact numeric result and type, produced by the selected tool.

Design guidance: learning/challenges/001_single_tool.md
Only public inputs may reach the model; expected is evaluator-only."""
from pathlib import Path
from typing import Any
from agentic_code_bench.core.challenge import load_challenge
from agentic_code_bench.core.model import call_openai_model
from agentic_code_bench.core.tool_execution import execute_tool_call
CHALLENGE_PATH = Path(__file__).resolve().parents[3] / 'challenges' / '001_single_tool.json'

def format_output(value: Any) -> Any:
    """Implement after the lesson design discussion."""
    raise NotImplementedError('Challenge 001: implement format_output after reviewing learning/challenges/001_single_tool.md')

def solve(model: str='gpt-5.6-luna') -> int | float:
    """Implement after the lesson design discussion."""
    raise NotImplementedError('Challenge 001: implement solve after reviewing learning/challenges/001_single_tool.md')
