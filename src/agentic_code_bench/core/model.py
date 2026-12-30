from functools import cache
from typing import Any, cast

from openai import OpenAI
from openai.types.responses import Response

from agentic_code_bench.config import api_key_configured, resolve_model


@cache
def get_openai_client() -> OpenAI:
    if not api_key_configured():
        raise RuntimeError(
            "OPENAI_API_KEY is not set. Add it to your environment "
            "or project .env file."
        )

    return OpenAI()


def convert_tool_definitions(tools: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [
        {
            "type": "function",
            "name": tool["name"],
            "description": tool["description"],
            "parameters": tool["parameters"],
        }
        for tool in tools
    ]


def call_openai_model(
    messages: list[dict[str, Any]],
    tools: list[dict[str, Any]],
    model: str | None = None,
    previous_response_id: str | None = None,
) -> Response:
    request: dict[str, Any] = {
        "model": resolve_model(model),
        "input": messages,
        "tools": convert_tool_definitions(tools),
    }
    if previous_response_id is not None:
        request["previous_response_id"] = previous_response_id

    return cast(Response, get_openai_client().responses.create(**request))
