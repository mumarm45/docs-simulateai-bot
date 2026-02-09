from core.llm_client import LLMClient
from core.prompts import Prompts
import logging

logger = logging.getLogger(__name__)


class RelevanceChecker:
    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client

    def check(self, question: str, retriever, k: int = 3) -> tuple[str, list[str]]:
        """
        Classify the question and return (classification, doc_contents).

        Returns:
            Tuple of (label, list_of_doc_page_contents)
            where label is one of: CAN_ANSWER, CALL_EXTERNAL_TOOL, NO_MATCH
        """
        top_docs = retriever.invoke(question)
        if not top_docs:
            logger.debug("No documents returned from retriever. Classifying as NO_MATCH.")
            return "NO_MATCH", []

        doc_contents = [doc.page_content for doc in top_docs[:k]]
        document_content = "\n\n".join(doc_contents)

        prompt = Prompts.generate_relevance_prompt(question, document_content)
        response = self.llm_client.invoke(prompt)
        llm_response = response.content.strip()

        valid_labels = {"CAN_ANSWER", "CALL_EXTERNAL_TOOL", "NO_MATCH"}
        if llm_response not in valid_labels:
            logger.debug(f"LLM returned invalid label '{llm_response}'. Defaulting to NO_MATCH.")
            classification = "NO_MATCH"
        else:
            logger.debug(f"Classification: '{llm_response}'.")
            classification = llm_response

        return classification, doc_contents
