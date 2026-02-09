"""Routing function: directs flow based on classification result."""

from typing import Literal
from agent.agent_state import AgentState


def route_after_classify(state: AgentState) -> Literal["generate_answer", "tool_call", "no_match"]:
    """Route based on classification result."""
    classification = state.get("classification", "NO_MATCH")
    if classification == "CAN_ANSWER":
        return "generate_answer"
    elif classification == "CALL_EXTERNAL_TOOL":
        return "tool_call"
    else:
        return "no_match"
