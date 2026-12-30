"""Challenge 015: Cost-Aware Diagnostic Planning.

Question: Investigate 18% checkout failures with six credits. Choose diagnostics
adaptively, distinguish sampled symptoms from supported contributors, investigate
rate-control configuration when valuable, and stop truthfully without remediation.
Learning goals: marginal information value, provenance, cohort comparisons,
application-owned reservations, idempotency, and evidence-bounded conclusions.
Output: status, message, stopping reason, hypothesis states, evidence, ledger,
operations, model decisions, execution steps, and model/tool counts.
"""

import json
from pathlib import Path
from typing import Any

from agentic_code_bench.core.challenge import load_challenge
from agentic_code_bench.core.diagnostic_tools import (
    INCIDENT_ID,
    SNAPSHOT_ID,
    Investigation,
)
from agentic_code_bench.core.model import call_openai_model

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[3]
    / "challenges"
    / "015_cost_aware_diagnostic_planning.json"
)
MAX_MODEL_TURNS = 12
MAX_TOOL_CALLS = 10


def solve(
    model: str = "gpt-5.6-luna",
    debug: bool = True,
    environment: Investigation | None = None,
) -> dict[str, Any]:
    """Run the real model against an isolated local diagnostic service."""
    challenge = load_challenge(CHALLENGE_PATH)
    environment = environment or Investigation()
    messages = challenge["messages"]
    previous_response_id: str | None = None
    steps: list[dict[str, Any]] = []

    def log(label: str, value: Any) -> None:
        if debug:
            print(f"[challenge_015] {label}: {json.dumps(value, indent=2)}", flush=True)

    def report(message: str, reason: str, turns: int) -> dict[str, Any]:
        result = {
            **environment.assessment(),
            "incident_id": INCIDENT_ID,
            "snapshot_id": SNAPSHOT_ID,
            "message": message,
            "stopping_reason": reason,
            "steps": steps,
            "model_turn_count": turns,
            "tool_request_count": len(steps),
        }
        if environment.ledger()["reserved"]:
            result["status"] = "escalated"
            result["limitations"].append("Unreconciled diagnostic charge needs review")
        log("final report", result)
        return result

    for turn in range(1, MAX_MODEL_TURNS + 1):
        log(
            "request",
            {
                "turn": turn,
                "previous_response_id": previous_response_id,
                "messages": messages,
                "tools": challenge["tools"],
            },
        )
        response = call_openai_model(
            messages=messages,
            tools=challenge["tools"],
            model=model,
            previous_response_id=previous_response_id,
        )
        log("complete observable response", response.model_dump(mode="json"))
        calls = [item for item in response.output if item.type == "function_call"]
        if calls:
            outputs: list[dict[str, Any]] = []
            for call in calls:
                if len(steps) >= MAX_TOOL_CALLS:
                    return report(
                        "Tool request limit reached", "application request bound", turn
                    )
                before = environment.ledger()
                args: Any = None
                try:
                    args = json.loads(call.arguments)
                    if not isinstance(args, dict) or call.name != "run_diagnostic":
                        raise ValueError(
                            "Only run_diagnostic with object arguments is available"
                        )
                    if set(args) != {"diagnostic", "rationale", "unresolved_question"}:
                        raise ValueError(
                            "Provide diagnostic, rationale and unresolved_question"
                        )
                    if any(
                        not isinstance(value, str) or not value.strip()
                        for value in args.values()
                    ):
                        raise ValueError("All arguments must be non-empty strings")
                    result = environment.run(args["diagnostic"])
                except (ValueError, TypeError) as error:
                    result = {"status": "blocked", "reason": str(error)}
                step = {
                    "tool": call.name,
                    "arguments": args,
                    "raw_arguments": call.arguments,
                    "call_id": call.call_id,
                    "response_id": response.id,
                    "before": before,
                    "result": result,
                    "assessment": environment.assessment(),
                }
                steps.append(step)
                log("execution and state transition; authorization=read-only", step)
                outputs.append(
                    {
                        "type": "function_call_output",
                        "call_id": call.call_id,
                        "output": json.dumps(
                            {**result, "assessment": environment.assessment()}
                        ),
                    }
                )
            messages = outputs
        else:
            try:
                final = json.loads(response.output_text)
                if not isinstance(final, dict):
                    raise ValueError("Final response must be an object")
                assessment = environment.assessment()
                if environment.ledger()["reserved"]:
                    raise ValueError("Reconcile pending diagnostics before finishing")
                if final.get("status") != assessment["status"]:
                    raise ValueError("Final status must match application assessment")
                if not all(
                    isinstance(final.get(key), str) and final[key].strip()
                    for key in ("message", "stopping_reason")
                ):
                    raise ValueError("Final message and stopping_reason are required")
                refs = final.get("evidence_refs")
                known = {item["evidence_ref"] for item in assessment["evidence"]}
                if not isinstance(refs, list) or any(
                    not isinstance(ref, str) or ref not in known for ref in refs
                ):
                    raise ValueError("Cite only collected evidence references")
                if assessment["status"] == "supported" and not refs:
                    raise ValueError("Supported findings require evidence references")
                result = report(final["message"], final["stopping_reason"], turn)
                result["model_final"] = final
                log("validated model final", final)
                return result
            except (ValueError, TypeError) as error:
                messages = [
                    {
                        "role": "user",
                        "content": (
                            f"Invalid final report: {error}. "
                            "Correct it or continue useful diagnostics."
                        ),
                    }
                ]
                log("blocked final report", str(error))
        previous_response_id = response.id
    return report(
        "Model turn limit reached; see evidence-bound assessment",
        "application turn bound",
        MAX_MODEL_TURNS,
    )
