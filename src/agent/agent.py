"""SIVerseAi agent.

The agent is Temporal workflow code: keep it deterministic. No network, file or database
access here, and no random values or datetime.now(). All side effects go through tools.
"""

from __future__ import annotations

from typing import Any

from aetherion_sdk import agent, toolExecutor


@agent(name="SIVerseAgent")
async def SIVerseAgent(payload: dict[str, Any]) -> dict[str, Any]:
    user_input = (payload or {}).get("input", "")
    if not user_input:
        return {"status": "error", "message": "No input provided."}

    result = await toolExecutor.execute("process_request", user_input)

    return {
        "status": "success",
        "message": "Request processed.",
        "data": result,
        "results": [],  # structured results for the Aetherion UI (download links, etc.)
    }
