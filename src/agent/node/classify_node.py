"""Classification node: retrieves docs and classifies the question."""

import logging
from agent.agent_state import AgentState
from core.prompts import Prompts

logger = logging.getLogger(__name__)


def create_classify_node(llm, retriever):
    """Factory that returns a classify node function."""

    def classify_node(state: AgentState) -> dict:
        question = state["question"]

        top_docs = retriever.invoke(question)
        if not top_docs:
            logger.debug("No documents returned. Classifying as NO_MATCH.")
            return {"classification": "NO_MATCH", "retrieved_docs": []}

        doc_contents = [doc.page_content for doc in top_docs[:3]]
        document_content = "\n\n".join(doc_contents)

        prompt = Prompts.generate_relevance_prompt(question, document_content)
        response = llm.invoke(prompt)
        llm_response = response.content.strip()

        valid_labels = {"CAN_ANSWER", "CALL_EXTERNAL_TOOL", "NO_MATCH"}
        if llm_response not in valid_labels:
            logger.debug(f"Invalid label '{llm_response}'. Defaulting to NO_MATCH.")
            classification = "NO_MATCH"
        else:
            classification = llm_response

        logger.info(f"Classification: {classification}")
        return {"classification": classification, "retrieved_docs": doc_contents}

    return classify_node
