# ruff: noqa: F401
"""Challenge 005: Agent Loop (learner scaffold).

Question:
Start with 100. First add 20. Wait for that tool result, then multiply the returned value by 3. Wait for that tool result, then subtract 10. Use exactly one tool per step, never calculate an operation yourself, and after the final tool result respond without calling another tool.

Learning goals:
Replace fixed response variables with a bounded loop.
Maintain response chaining and execution evidence.
Validate completion separately from absence of a call.

Output contract:
Dictionary: steps, result, call_count, model_turn_count.

Design guidance: learning/challenges/005_agent_loop.md
Only public inputs may reach the model; expected is evaluator-only."""
import json
from pathlib import Path
from typing import Any
from agentic_code_bench.core.challenge import load_challenge
from agentic_code_bench.core.model import call_openai_model as call_openai_model
from agentic_code_bench.core.tools import TOOL_REGISTRY
CHALLENGE_PATH = Path(__file__).resolve().parents[3] / 'challenges' / '005_agent_loop.json'
MAX_MODEL_TURNS = 4

def solve(model: str='gpt-5.6-luna', debug: bool=True) -> dict[str, Any]:
    """Implement after the lesson design discussion."""
    raise NotImplementedError('Challenge 005: implement solve after reviewing learning/challenges/005_agent_loop.md')
