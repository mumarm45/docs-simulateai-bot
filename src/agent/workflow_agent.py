"""LangGraph agent pipeline: classify -> route -> answer."""

from langgraph.graph import StateGraph, START, END

from agent.agent_state import AgentState
from agent.node import (
    create_classify_node,
    create_generate_answer_node,
    create_tool_call_node,
    create_no_match_node,
    route_after_classify,
)
from core.llm_client import LLMClient
from service.mock_service import TOOLS


def build_graph(llm_client: LLMClient, retriever):
    """Build and compile the LangGraph pipeline."""

    llm = llm_client.client
    llm_with_tools = llm_client.bind_tools(TOOLS)

    # --- Assemble the graph ---
    graph = StateGraph(AgentState)

    graph.add_node("classify", create_classify_node(llm, retriever))
    graph.add_node("generate_answer", create_generate_answer_node(llm))
    graph.add_node("tool_call", create_tool_call_node(llm_with_tools))
    graph.add_node("no_match", create_no_match_node())

    graph.add_edge(START, "classify")
    graph.add_conditional_edges(
        "classify",
        route_after_classify,
        {
            "generate_answer": "generate_answer",
            "tool_call": "tool_call",
            "no_match": "no_match",
        }
    )
    graph.add_edge("generate_answer", END)
    graph.add_edge("tool_call", END)
    graph.add_edge("no_match", END)

    return graph.compile()

def main():
    grpaph = build_graph(llm_client=LLMClient(), retriever=None);
    print(grpaph.get_graph().draw_mermaid())

if __name__ == "__main__":    
    main()    
      
