# LangGraph Learning

A progressive, hands-on tutorial for building stateful AI agent workflows with [LangGraph](https://langchain-ai.github.io/langgraph/). Each notebook introduces a new concept — starting from simple linear graphs and building up to tool-calling agents, memory, observability, and human-in-the-loop patterns — all powered by Google Gemini models.

## What You'll Learn

| # | Topic | File | Key Concepts |
|---|-------|------|--------------|
| 1 | Simple Graph | `1_simple_graph.ipynb` | `StateGraph`, `TypedDict` state, linear edges, graph visualization |
| 2 | Conditional Routing | `2_graph_with_condition.ipynb` | `add_conditional_edges`, routing functions |
| 3 | LLM Chatbot | `3_chatbot.ipynb` | `init_chat_model`, `add_messages` reducer, multi-turn chat |
| 4 | Tool Calling | `4_tool_call.ipynb` | `@tool` decorator, `bind_tools`, `ToolNode`, `tools_condition` |
| 5 | Tool-Calling Agent | `5_tool_call_agent.ipynb` | Agentic loop (tools → chatbot edge), multi-step reasoning |
| 6 | Memory | `6_memory.ipynb` | `MemorySaver` checkpointer, thread-based conversation persistence |
| 7 | LangSmith Tracing | `7_langsmith_tracing.ipynb` | `@traceable` decorator, observability with LangSmith |
| 8 | Human-in-the-Loop | `8_HITL.py` | `interrupt()`, `Command(resume=...)`, human approval workflows |

## Prerequisites

- **Python 3.11+**
- **[uv](https://docs.astral.sh/uv/)** — fast Python package manager (used for dependency management)
- **Google Gemini API key** — get one from [Google AI Studio](https://aistudio.google.com/apikey)
- **LangSmith API key** *(optional, only for notebook 7)* — sign up at [smith.langchain.com](https://smith.langchain.com/)

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/hardik1007/langgraph-learning.git
cd langgraph-learning
```

### 2. Install dependencies

```bash
uv sync
```

This reads `pyproject.toml` and installs all required packages into a `.venv` virtual environment.

### 3. Configure environment variables

Copy the sample env file and fill in your API keys:

```bash
cp sample.env .env
```

Edit `.env` with your keys:

```env
GOOGLE_API_KEY=<your-google-api-key>
LANGSMITH_API_KEY=<your-langsmith-api-key>    # optional, for notebook 7
LANGSMITH_TRACING=true
LANGSMITH_ENDPOINT="https://api.smith.langchain.com"
LANGSMITH_PROJECT="langgraph-learning"
```

| Variable | Required | Used In |
|----------|----------|---------|
| `GOOGLE_API_KEY` | Yes | Notebooks 3–8, `main.py` |
| `LANGSMITH_API_KEY` | No | Notebook 7 |
| `LANGSMITH_TRACING` | No | Notebook 7 |
| `LANGSMITH_ENDPOINT` | No | Notebook 7 |
| `LANGSMITH_PROJECT` | No | Notebook 7 |

## Running

### Jupyter Notebooks (1–7)

```bash
uv run jupyter notebook
```

Open any of the numbered `.ipynb` files and run the cells sequentially.

### Human-in-the-Loop Script

```bash
uv run python 8_HITL.py
```

This is an interactive script — it will prompt you in the terminal for approval before executing stock purchases.

### Utility: List Available Gemini Models

```bash
uv run python main.py
```

## Project Structure

```
langgraph-learning/
├── 1_simple_graph.ipynb          # Basic linear state graph
├── 2_graph_with_condition.ipynb  # Conditional edge routing
├── 3_chatbot.ipynb               # LLM-powered chatbot
├── 4_tool_call.ipynb             # Single tool invocation
├── 5_tool_call_agent.ipynb       # Multi-step tool-calling agent
├── 6_memory.ipynb                # Checkpointer-based memory
├── 7_langsmith_tracing.ipynb     # LangSmith observability
├── 8_HITL.py                     # Human-in-the-Loop workflow
├── main.py                       # Utility to list Gemini models
├── sample.env                    # Environment variable template
├── pyproject.toml                # Project metadata & dependencies
├── uv.lock                       # Locked dependency versions
└── README.md
```

## Dependencies

| Package | Purpose |
|---------|---------|
| `langgraph` | Core framework for building stateful agent graphs |
| `langchain` | LLM abstraction layer |
| `langchain-google-genai` | Google Gemini integration for LangChain |
| `google-generativeai` | Google's Generative AI Python SDK |
| `python-dotenv` | Loads environment variables from `.env` |
| `notebook` | Jupyter notebook runtime |

## License

This project is for educational purposes. Feel free to use and modify.
