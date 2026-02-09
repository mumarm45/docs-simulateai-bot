from core.llm_client import LLMClient
from core.prompts import Prompts
import logging

logger = logging.getLogger(__name__)


class GenerateAnswer:
	def __init__(self, llm_client: LLMClient):
		self.llm_client = llm_client

	def generate_answer(self, question: str, document_content: list[str]) -> str:
		if not document_content:
			return "I'm sorry, I don't have enough information to answer that question."

		combined = "\n\n".join(content for content in document_content if content)
		if not combined.strip():
			return "I'm sorry, I don't have enough information to answer that question."

		prompt = Prompts.generate_prompt(question, combined)
		response = self.llm_client.invoke(prompt)
		return response.content.strip()
