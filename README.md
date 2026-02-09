# Trenkwalder RAG Chatbot

A retrieval-augmented generation (RAG) chatbot that answers questions about company policies using static documents, with routing to mock external services for dynamic employee data.

## Architecture

```
User Question
     |
     v
[VerifyChecker.process()]  (Agent Orchestrator)
     |
     v
[RelevanceChecker]  ->  retriever.invoke()  ->  LLM classifies
     |
     +-- CAN_ANSWER ----------> [GenerateAnswer] -> LLM answer from docs
     |
     +-- CALL_EXTERNAL_TOOL --> [CallExternalTool] -> LLM extracts tool+args
     |                               -> mock_service -> tool result
     |                               -> LLM formats natural response
     |
     +-- NO_MATCH -------------> Static fallback message
```

### How It Works

1. **Retrieval**: User question is sent to a hybrid retriever (50% BM25 keyword search + 50% ChromaDB vector similarity)
2. **Classification**: The LLM classifies the question as one of three labels based on retrieved documents
3. **Routing**:
   - `CAN_ANSWER`: Documents contain the answer — the LLM generates a response from document context
   - `CALL_EXTERNAL_TOOL`: Question requires dynamic data — the LLM extracts a tool name + arguments, the mock service is called, and the result is formatted naturally
   - `NO_MATCH`: No relevant information found — a static fallback message is returned







## Setup

1. Clone the repository
2. Create a virtual environment: `python -m venv .venv && source .venv/bin/activate`
3. Install dependencies: `pip install -e .`
4. Create a `.env` file with your Anthropic API key:
   ```
   ANTHROPIC_API_KEY=sk-ant-...
   ```
5. Start the app:
   ```bash
   cd src && python gradio_app.py
   ```
6. Open http://localhost:5500

## Design Decisions

- **No LangChain agents framework**: Tool dispatch uses a simple JSON extraction prompt + registry dict. This keeps the system transparent and debuggable compared to LangChain's agent abstraction.
- **Single shared LLMClient**: All pipeline components share one client instance, avoiding redundant API connections.
- **Hybrid retrieval (BM25 + vector)**: Balances keyword matching with semantic similarity for better recall.
- **Tool results fed through LLM**: Raw tool output is passed to a specialized prompt, producing natural conversational responses rather than raw data.
- **Classification before generation**: The relevance checker prevents hallucination by only generating answers when documents are relevant, and routes to external tools when needed.
- **Default employee ID**: When a user asks "How many vacation days do I have?" without specifying an ID, the system defaults to E001 for demo purposes.
