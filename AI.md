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
Run `python3 .ai_cache/update_cache.py` after significant file changes.

## Post-Task Protocol
After completing a task:
1. Update **CHANGELOG.md** with a new entry.
2. Update **CURRENT_STATE.md** if architecture or goals changed.
3. Run the sync script to update the machine-readable cache.

---
*Status: ACTIVE | System: Living Knowledge Base*
