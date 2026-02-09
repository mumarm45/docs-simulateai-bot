import json
import logging
from core.llm_client import LLMClient
from src.service.mock_service import TOOL_REGISTRY
from core.prompts import Prompts

logger = logging.getLogger(__name__)

class CallExternalTool:
    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client

    def execute(self, question: str) -> str:
        """
        Use the LLM to extract tool name + args from the question,
        then dispatch to the appropriate mock service function.
        """
        _TOOL_EXTRACTION_PROMPT = Prompts.generate_tool_call_prompt(question="{question}")
        prompt = _TOOL_EXTRACTION_PROMPT.format(question=question)
        response = self.llm_client.invoke(prompt)
        raw = response.content.strip()

        # Strip markdown fences if present
        raw = raw.removeprefix("```json").removeprefix("```").removesuffix("```").strip()

        logger.debug(f"Tool extraction LLM response: {raw}")

        try:
            parsed = json.loads(raw)
            tool_name = parsed.get("tool_name", "none")
            tool_args = parsed.get("args", {})
        except json.JSONDecodeError:
            logger.warning(f"Failed to parse tool extraction response: {raw}")
            return "I wasn't able to determine which service to call. Could you rephrase your question?"

        if tool_name == "none" or tool_name not in TOOL_REGISTRY:
            logger.debug(f"Tool '{tool_name}' not found in registry.")
            return "I don't have access to an external service that can answer that question."

        tool_fn = TOOL_REGISTRY[tool_name]
        try:
            result = tool_fn(**tool_args)
            logger.info(f"Tool '{tool_name}' executed with args {tool_args}")
            return result
        except TypeError as e:
            logger.error(f"Tool '{tool_name}' call failed: {e}")
            return f"I tried to look that up but encountered an error. Please check the employee ID and try again."
