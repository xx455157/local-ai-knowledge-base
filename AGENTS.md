# AGENTS.md

## Cursor Cloud specific instructions

### Overview

This is a Python-based Local AI Knowledge Base application (本地 AI 知識庫). It provides a Gradio Web UI for document ingestion, vector search, and Q&A over local documents. There is one service: the Python application itself, serving a Gradio UI on port 7860.

### Running the application

```bash
python3 main.py
# or the simplified launcher:
python3 run_simple.py
```

The Gradio UI will be available at `http://localhost:7860`.

### Running tests

```bash
python3 test_core.py
```

There is no separate linter or type-checker configured in this project.

### Known issues

- The chat Q&A feature (`💬 智能問答` tab) throws a message format error on Gradio 6.x because `main.py` returns `[message, response]` lists instead of the `{"role": ..., "content": ...}` dicts that Gradio 6 `Chatbot` expects. Document management and system status tabs work correctly.
- The `requirements.txt` lists many heavy dependencies (chromadb, sentence-transformers, langchain, etc.) that are not used by the actual code. The minimal set of runtime dependencies is: `pyyaml loguru watchdog pydantic fastapi uvicorn gradio requests`.

### Project structure

- `main.py` / `run_simple.py` — application entry points
- `src/core/` — config, logging, file monitoring
- `src/knowledge/` — document parsing, vector store (custom TF-IDF, not ChromaDB)
- `config/config.yaml` — main configuration file
- `data/documents/` — document ingestion directory (auto-synced)
- `test_core.py` — core module tests
