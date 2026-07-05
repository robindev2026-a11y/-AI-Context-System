# CURRENT STATE

## Project Overview
[Describe your project mission and core purpose here]

## Architecture & Tech Stack
- **Language:** [e.g. Swift, TypeScript, Python]
- **Frameworks:** [e.g. SwiftUI, React, FastAPI]
- **Databases:** [e.g. Firebase, PostgreSQL]

## Non-Negotiables (Product Principles)
- [Rule 1: e.g. "No external libraries without approval"]
- [Rule 2: e.g. "Strictly follow clean architecture"]

## Active Goals
1. [Active Task A]
2. [Active Task B]

## Engineering Conventions
- **Naming:** [e.g. camelCase for variables]
- **Testing:** [e.g. XCTest, Jest]

## Known Issues / Open Decisions
- [Item 1]

## Context Cache Usage

First-time setup:

```bash
bash setup.sh
```

Search project memory:

```bash
./ai-lookup "roles"
```

Save reusable lookup answers:

```bash
./ai-save "roles" "The project uses one login identity with role assignments." AI.md CURRENT_STATE.md
```

After significant changes:

```bash
.venv/bin/python .ai_cache/update_cache.py
```

Python 3.12 is recommended for ChromaDB semantic search.
