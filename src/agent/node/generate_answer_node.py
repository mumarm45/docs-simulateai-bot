"""RAG answer generation node: answers from retrieved documents."""

from langchain_core.messages import AIMessage
from agent.agent_state import AgentState
from core.prompts import Prompts


def create_generate_answer_node(llm):
    """Factory that returns a generate_answer node function."""

    def generate_answer_node(state: AgentState) -> dict:
        question = state["question"]
        doc_contents = state["retrieved_docs"]

        if not doc_contents:
            answer = "I'm sorry, I don't have enough information to answer that question."
        else:
            combined = "\n\n".join(c for c in doc_contents if c)
            if not combined.strip():
                answer = "I'm sorry, I don't have enough information to answer that question."
            else:
                prompt = Prompts.generate_prompt(question, combined)
                response = llm.invoke(prompt)
                answer = response.content.strip()

        return {"answer": answer, "messages": [AIMessage(content=answer)]}

    return generate_answer_node
