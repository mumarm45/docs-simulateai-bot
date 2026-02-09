"""
Agent orchestrator: routes questions through the classification -> answer pipeline.
"""

import logging
from core.llm_client import LLMClient
from core.prompts import Prompts
from agent.relevance_checker import RelevanceChecker
from agent.generate_answer import GenerateAnswer
from agent.call_external_tool import CallExternalTool
from agent.agent_state import AgentState

logger = logging.getLogger(__name__)

class VerifyChecker:
	"""
	Orchestrates the agent pipeline:
	  1. RelevanceChecker classifies the question.
	  2. Routes to GenerateAnswer, CallExternalTool, or a static NO_MATCH response.
	"""

	def __init__(self, llm_client: LLMClient, retriever):
		self.llm_client = llm_client
		self.retriever = retriever
		self._relevance_checker = RelevanceChecker(llm_client)
		self._answer_generator = GenerateAnswer(llm_client)
		self._external_tool = CallExternalTool(llm_client)

	def process(self, question: str) -> str:
		"""
		Run the full agent pipeline for a user question.

		Returns:
			The final answer string to display to the user.
		"""
		state = AgentState(question=question)

		classification, doc_contents = self._relevance_checker.check(
			question=question,
			retriever=self.retriever,
		)
		state.classification = classification
		state.retrieved_docs = doc_contents
		logger.info(f"Classification for question: {classification}")

		if classification == "CAN_ANSWER":
			answer = self._answer_generator.generate_answer(
				question=question,
				document_content=doc_contents,
			)
			state.answer = answer

		elif classification == "CALL_EXTERNAL_TOOL":
			tool_result = self._external_tool.execute(question)
			state.tool_result = tool_result

			prompt = Prompts.generate_tool_answer_prompt(question, tool_result)
			response = self.llm_client.invoke(prompt)
			answer = response.content.strip()
			state.answer = answer

		else:  
			answer = Prompts.generate_no_match_response()
			state.answer = answer

		logger.debug(state.summary())
		return answer
