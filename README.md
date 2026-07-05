# AI Context System

A portable, multi-agent context management system for AI-assisted engineering. This system provides "Memory" and "State Awareness" to any AI agent (Cursor, Gemini, Claude, etc.) working on any codebase.

## 🚀 The Multi-Agent Context Strategy

When working with AI agents on evolving codebases, context decays. This system solves that using a **Hybrid Knowledge Base**:

1.  **The Ledger (Authoritative)**: Markdown files that track architectural intent, non-negotiables, and history.
2.  **The Brain (Machine-Readable)**: A local SQLite metadata cache and a ChromaDB vector store for semantic search.

## 📦 Installation

1.  Clone this repository or copy the folder into your project root.
2.  Run the setup script:
    ```bash
    chmod +x setup.sh
    ./setup.sh
    ```

The setup script creates a local `.venv`, installs `.ai_cache/requirements.txt`, and builds the first cache. Python 3.12 is recommended for ChromaDB.

If your default Python is too new for a dependency, pass the interpreter explicitly:

```bash
AI_CONTEXT_PYTHON=/path/to/python3.12 ./setup.sh
```

## 🛠 Usage Protocol

Add this instruction to your AI agent's initial prompt or `.cursorrules`:
> "Read AI.md and follow the protocol. Use `./ai-lookup` for project-memory questions. Save reusable lookup results with `./ai-save`. Sync project memory using `.venv/bin/python .ai_cache/update_cache.py` after file changes."

### File Structure:
- **`AI.md`**: The entry point/bootloader for any AI agent.
- **`CURRENT_STATE.md`**: The live snapshot of architecture and active goals.
- **`CHANGELOG.md`**: Chronological history of technical decisions.
- **`AI_LOOKUP_MEMORY.md`**: Compact reusable answers learned through lookup.
- **`.ai_cache/`**: Contains the local databases and synchronization logic.
- **`ai-lookup`**: Short semantic lookup helper.
- **`ai-save`**: Save compact lookup answers.

## 🧠 Core Scripts
- `update_cache.py`: Detects file changes and syncs metadata to SQLite.
- `vector_sync.py`: Indexes the codebase into ChromaDB for conceptual search.
- `search_cache.py`: Searches saved lookup memory first, then semantic memory, with keyword fallback.
- `save_lookup.py`: Appends durable answers to `AI_LOOKUP_MEMORY.md`.

## 🔎 Daily Use

```bash
./ai-lookup "roles"
./ai-lookup "native apps"
./ai-save "roles" "The project uses one login identity with role assignments." AI.md CURRENT_STATE.md
.venv/bin/python .ai_cache/update_cache.py
```

---
*Open Source | Distributed under MIT License*
