# AI Lookup Memory

This file stores compact answers learned through lookup, correction, or multi-file reasoning.

Purpose: if a future AI/user asks the same project question again, search this file first before spending tokens across many source files.

Use:

```bash
./ai-lookup "roles"
./ai-save "roles" "The project uses one login identity with role assignments." AI.md CURRENT_STATE.md
```

## Save Rules

Save a lookup result here when:

- The answer required searching multiple project files.
- The user corrected a misunderstanding.
- The answer is durable project knowledge.
- The answer will likely be asked again.

Do not save:

- Temporary command output.
- One-off status updates.
- Sensitive data, secrets, or real user data.
- Domain-specific advice as if it were verified expert judgment.


## 2026-07-05 - framework setup prerequisites

Question: framework setup prerequisites

Answer:
The AI Context System setup creates .venv, installs .ai_cache/requirements.txt, builds SQLite and ChromaDB caches, recommends Python 3.12, supports AI_CONTEXT_PYTHON override, and provides ai-lookup plus ai-save for reusable project memory.

Sources:

- `AI.md`
- `README.md`
- `setup.sh`
- `.ai_cache/README.md`
