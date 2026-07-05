# AI Context Cache

This folder provides a Python-based project memory layer.

- `update_cache.py` records file hashes in `.ai_cache/project_context.db`.
- `vector_sync.py` builds ChromaDB semantic memory when dependencies are installed.
- `search_cache.py` searches saved lookup memory first, then semantic memory, with keyword fallback.
- `save_lookup.py` saves compact reusable answers into `AI_LOOKUP_MEMORY.md`.

Generated databases are ignored by git:

- `.ai_cache/project_context.db`
- `.ai_cache/vector_db/`

## First-Time Setup

Python 3.12 is recommended for ChromaDB.

```bash
bash setup.sh
```

If your default `python3` is too new for a dependency, pass a Python 3.12 interpreter explicitly:

```bash
AI_CONTEXT_PYTHON=/path/to/python3.12 bash setup.sh
```

## Use

```bash
./ai-lookup "roles"
./ai-save "roles" "The project uses one login identity with role assignments." AI.md CURRENT_STATE.md
```

After significant file changes:

```bash
.venv/bin/python .ai_cache/update_cache.py
```

Plain `python3 .ai_cache/search_cache.py "roles"` works in fallback mode when dependencies are not installed.

