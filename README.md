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
3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## 🛠 Usage Protocol

Add this instruction to your AI agent's initial prompt or `.cursorrules`:
> "Read AI.md and follow the protocol. Sync project memory using `.ai_cache/update_cache.py` before starting."

### File Structure:
- **`AI.md`**: The entry point/bootloader for any AI agent.
- **`CURRENT_STATE.md`**: The live snapshot of architecture and active goals.
- **`CHANGELOG.md`**: Chronological history of technical decisions.
- **`.ai_cache/`**: Contains the local databases and synchronization logic.

## 🧠 Core Scripts
- `update_cache.py`: Detects file changes and syncs metadata to SQLite.
- `vector_sync.py`: Indexes the codebase into ChromaDB for conceptual search.
- `search_cache.py`: Utility to test what the AI "remembers" about a concept.

---
*Open Source | Distributed under MIT License*
