"""Tracks the state of a single agent pipeline execution."""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class AgentState:
    question: str = ""
    classification: Optional[str] = None
    retrieved_docs: list[str] = field(default_factory=list)
    tool_name: Optional[str] = None
    tool_result: Optional[str] = None
    answer: Optional[str] = None

    def summary(self) -> str:
        return (
            f"[AgentState] question='{self.question[:50]}' "
            f"classification={self.classification} "
            f"tool={self.tool_name}"
        )
