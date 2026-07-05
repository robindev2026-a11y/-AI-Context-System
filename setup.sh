#!/bin/bash
set -euo pipefail

# --- AI Context System Setup ---
# Generic installer for any project.

echo "🚀 Initializing AI Context System..."

# Create structure
mkdir -p .ai_cache

PYTHON_BIN="${AI_CONTEXT_PYTHON:-}"
if [ -z "$PYTHON_BIN" ]; then
    if command -v python3.12 >/dev/null 2>&1; then
        PYTHON_BIN="$(command -v python3.12)"
    else
        PYTHON_BIN="$(command -v python3 || true)"
    fi
fi

if [ -z "$PYTHON_BIN" ]; then
    echo "❌ Error: Python 3 not found."
    exit 1
fi

echo "🐍 Using Python: $PYTHON_BIN"
"$PYTHON_BIN" --version

# Install dependencies
echo "🧪 Creating local virtual environment..."
"$PYTHON_BIN" -m venv .venv

echo "📦 Installing dependencies..."
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r .ai_cache/requirements.txt

# Initial sync
echo "🔄 Rebuilding local project memory..."
.venv/bin/python .ai_cache/update_cache.py

echo "✅ Ready. Add 'Read AI.md' to your agent's initial prompt."
echo "🔎 Search with: ./ai-lookup \"your query\""
echo "💾 Save lookup memory with: ./ai-save \"topic\" \"compact answer\""
