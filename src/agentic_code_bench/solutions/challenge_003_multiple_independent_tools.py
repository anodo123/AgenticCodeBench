# ruff: noqa: F401
"""Challenge 003: Multiple Independent Tools (learner scaffold).

Question:
Find both the area and perimeter of a rectangle with width 8 units and height 5 units. Use the available tools for both calculations.

Learning goals:
Collect all actual function calls.
Validate missing and duplicate work.
Avoid inventing an execution order requirement.

Output contract:
Dictionary: calls containing tool/arguments/result, and call_count.

Design guidance: learning/challenges/003_multiple_independent_tools.md
Only public inputs may reach the model; expected is evaluator-only."""
import json
from pathlib import Path
from typing import Any
from agentic_code_bench.core.challenge import load_challenge
from agentic_code_bench.core.model import call_openai_model
from agentic_code_bench.core.tools import TOOL_REGISTRY
CHALLENGE_PATH = Path(__file__).resolve().parents[3] / 'challenges' / '003_multiple_independent_tools.json'

def solve(model: str='gpt-5.6-luna') -> dict[str, Any]:
    """Implement after the lesson design discussion."""
    raise NotImplementedError('Challenge 003: implement solve after reviewing learning/challenges/003_multiple_independent_tools.md')
