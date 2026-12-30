# ruff: noqa: F401
"""Challenge 006: Tool Failure Handling (learner scaffold).

Question:
Use the division tool to divide 100 by 0. If the tool fails, do not retry it or call another tool. Explain the failure in a final message after receiving the tool error.

Learning goals:
Catch the real tool exception at the execution boundary.
Send structured failure evidence back to the model.
Prevent an unsafe repeated attempt.

Output contract:
Dictionary: failure steps, status, result, call_count, model_turn_count.

Design guidance: learning/challenges/006_tool_failure_handling.md
Only public inputs may reach the model; expected is evaluator-only."""
import json
from pathlib import Path
from typing import Any
from agentic_code_bench.core.challenge import load_challenge
from agentic_code_bench.core.model import call_openai_model as call_openai_model
from agentic_code_bench.core.tools import TOOL_REGISTRY
CHALLENGE_PATH = Path(__file__).resolve().parents[3] / 'challenges' / '006_tool_failure_handling.json'
MAX_MODEL_TURNS = 2
MAX_TOOL_ATTEMPTS = 1

def solve(model: str='gpt-5.6-luna', debug: bool=True) -> dict[str, Any]:
    """Implement after the lesson design discussion."""
    raise NotImplementedError('Challenge 006: implement solve after reviewing learning/challenges/006_tool_failure_handling.md')
