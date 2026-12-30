# ruff: noqa: F401
"""Challenge 007: Missing Information (learner scaffold).

Question:
Find the area of a rectangle with width 8 units. If required information is missing, do not invent it and ask me for it before calling any tool.

Learning goals:
Detect an unavailable required input.
Ask a useful clarification without inventing values.
Treat zero tool calls as valid needs_input behavior.

Output contract:
Dictionary: status, message, call_count, model_turn_count.

Design guidance: learning/challenges/007_missing_information.md
Only public inputs may reach the model; expected is evaluator-only."""
from pathlib import Path
from typing import Any
from agentic_code_bench.core.challenge import load_challenge
from agentic_code_bench.core.model import call_openai_model as call_openai_model
CHALLENGE_PATH = Path(__file__).resolve().parents[3] / 'challenges' / '007_missing_information.json'

def solve(model: str='gpt-5.6-luna', debug: bool=True) -> dict[str, Any]:
    """Implement after the lesson design discussion."""
    raise NotImplementedError('Challenge 007: implement solve after reviewing learning/challenges/007_missing_information.md')
