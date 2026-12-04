"""Tools for the SIVerseAi agent. Any external I/O (LLM calls, ERP APIs, storage) belongs here."""

from __future__ import annotations

import logging
from typing import Any

from aetherion_sdk import tool

from src.prompts import SYSTEM_PROMPT

logger = logging.getLogger(__name__)


@tool()
async def process_request(user_input: str) -> dict[str, Any]:
    """Handle one user request. Placeholder until the problem statement is final."""
    logger.info("process_request received %d chars", len(user_input))

    # TODO: call the LLM with SYSTEM_PROMPT + user_input and act on the response.
    return {
        "input": user_input,
        "prompt_loaded": bool(SYSTEM_PROMPT),
        "output": "Not implemented yet.",
    }
