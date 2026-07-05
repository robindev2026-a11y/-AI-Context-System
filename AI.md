# AI Context Management System

This project uses a living knowledge base to maintain continuity and prevent instruction decay across AI sessions.

## Mandatory Pre-Task Protocol
Before starting **ANY** task, you must read these files in order:
1. **[CURRENT_STATE.md](./CURRENT_STATE.md)**: Understand the current architecture, active goals, and conventions.
2. **[CHANGELOG.md](./CHANGELOG.md)**: Review the last 5-10 entries to understand recent changes and decisions.

## Local Context Cache & Semantic Memory
This project uses a hybrid caching system to speed up processing:
- **Metadata Cache:** `.ai_cache/project_context.db` (SQLite) for fast change detection.
- **Semantic Memory:** `.ai_cache/vector_db` (ChromaDB) for conceptual searches.
- **Sync Script:** `.ai_cache/update_cache.py`
- **Saved Lookup Memory:** `AI_LOOKUP_MEMORY.md` for compact reusable answers.
Run `.venv/bin/python .ai_cache/update_cache.py` after significant file changes.

## Auto Lookup Rule
When the user asks a project-memory question, automatically use:

```bash
./ai-lookup "<user question or topic>"
```

Read the highest-signal returned files or snippets before answering.

## Auto Save Rule
After answering a project-memory question, save the compact result when the answer required lookup, correction, or reasoning that should be reused:

```bash
./ai-save "<question or topic>" "<compact durable answer>" <source files...>
```

Do not save temporary command output, secrets, real user data, or one-off status updates.

## Post-Task Protocol
After completing a task:
1. Update **CHANGELOG.md** with a new entry.
2. Update **CURRENT_STATE.md** if architecture or goals changed.
3. Save reusable lookup answers with `./ai-save` when applicable.
4. Run the sync script to update the machine-readable cache.

---
*Status: ACTIVE | System: Living Knowledge Base*
