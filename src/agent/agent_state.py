"""LangGraph state schema for the agent pipeline."""

from typing import Optional
from typing_extensions import TypedDict, Annotated
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    """State that flows through the LangGraph pipeline."""
    question: str
    messages: Annotated[list[BaseMessage], add_messages]
    classification: Optional[str]
    retrieved_docs: list[str]
    answer: Optional[str]
