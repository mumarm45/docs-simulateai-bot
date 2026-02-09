import gradio as gr
from langchain_core.messages import HumanMessage
from core.llm_client import LLMClient
from config.settings import settings
from service.create_vector import VectorCreator
from agent.workflow_agent import build_graph


llm_client = LLMClient()

vector_creator = VectorCreator()
retriever = vector_creator.create_vector()

# Build and compile the LangGraph pipeline
graph = build_graph(llm_client=llm_client, retriever=retriever)


def chat(message: str, history: list) -> tuple[list, str]:
	if not message.strip():
		return history, ""

	result = graph.invoke({
		"question": message,
		"messages": [HumanMessage(content=message)],
		"classification": None,
		"retrieved_docs": [],
		"answer": None,
	})

	answer = result.get("answer", "Something went wrong. Please try again.")

	history.append({"role": "user", "content": message})
	history.append({"role": "assistant", "content": answer})
	return history, ""

with gr.Blocks() as demo:
    gr.Markdown("# Company Policy Assistant")
    gr.Markdown(
        "Ask about company policies, onboarding, leave, or look up employee info.\n\n"
        "**Try:** *What is the PTO policy?* | *How many vacation days does E001 have?* | *What benefits does the company offer?*"
    )

    chatbot_ui = gr.Chatbot()
    msg = gr.Textbox(placeholder="Ask a question...", label="Your question")
    clear = gr.Button("Clear")

    msg.submit(chat, [msg, chatbot_ui], [chatbot_ui, msg])
    clear.click(lambda: [], None, chatbot_ui)


if __name__ == "__main__":
    demo.launch(server_name=settings.SERVER_HOST, server_port=settings.SERVER_PORT)
