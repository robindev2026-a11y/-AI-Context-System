# CHANGELOG

## 2026-07-05 - Prerequisite Setup And Lookup Memory Added
**What changed:**
- Setup now creates a local `.venv`, installs requirements, and runs the first cache build.
- Documented Python 3.12 as the recommended ChromaDB runtime.
- Added `ai-lookup` for short project-memory lookup.
- Added `ai-save` and `AI_LOOKUP_MEMORY.md` for reusable answers learned through lookup.
- Added fallback-safe search/cache scripts so projects can still search without ChromaDB installed.
- Narrowed cache ignore rules so `.ai_cache` docs/scripts are searchable while generated DB/vector files stay local.

**Why:**
- New projects should inherit the full prerequisite flow and saved lookup behavior automatically.

**Affected areas:**
- Setup
- README
- AI protocol
- Context cache scripts

## [YYYY-MM-DD] - Project Initialization
**What changed:** 
- Initialized the AI Context Management System.
- Established primary documentation templates.

**Why:** 
- To enable long-term continuity and semantic memory for AI agents.

**Affected areas:** 
- Root documentation.
