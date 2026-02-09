"""No-match node: returns static fallback when question can't be handled."""

from langchain_core.messages import AIMessage
from agent.agent_state import AgentState
from core.prompts import Prompts


def create_no_match_node():
    """Factory that returns a no_match node function."""

    def no_match_node(state: AgentState) -> dict:
        answer = Prompts.generate_no_match_response().strip()
        return {"answer": answer, "messages": [AIMessage(content=answer)]}

    return no_match_node
