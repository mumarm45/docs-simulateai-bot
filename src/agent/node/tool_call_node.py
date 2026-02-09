"""Tool call node: uses Claude's native tool calling to invoke HR tools."""

import logging
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage, ToolMessage
from agent.agent_state import AgentState
from core.prompts import Prompts
from service.mock_service import TOOL_REGISTRY

logger = logging.getLogger(__name__)


def create_tool_call_node(llm_with_tools):
    """Factory that returns a tool_call node function."""

    def tool_call_node(state: AgentState) -> dict:
        question = state["question"]

        system_prompt = Prompts.generate_tool_system_prompt()
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=question),
        ]

        # First LLM call: Claude decides which tool to call
        response = llm_with_tools.invoke(messages)
        messages.append(response)

        # If Claude made tool calls, execute them
        if response.tool_calls:
            for tool_call in response.tool_calls:
                tool_name = tool_call["name"]
                tool_args = tool_call["args"]

                if tool_name in TOOL_REGISTRY:
                    tool_fn = TOOL_REGISTRY[tool_name]
                    result = tool_fn.invoke(tool_args)
                else:
                    result = f"Tool '{tool_name}' not found."

                messages.append(ToolMessage(
                    content=str(result),
                    tool_call_id=tool_call["id"],
                ))

            # Second LLM call: Claude naturally incorporates the tool results
            final_response = llm_with_tools.invoke(messages)
            answer = final_response.content.strip()
        else:
            # Claude didn't call any tools -- use its direct response
            answer = response.content.strip() if response.content else \
                "I wasn't able to determine which service to call. Could you rephrase?"

        return {"answer": answer, "messages": [AIMessage(content=answer)]}

    return tool_call_node
