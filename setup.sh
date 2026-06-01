#!/bin/bash

# --- AI Context System Setup ---
# Generic installer for any project.

echo "🚀 Initializing AI Context System..."

# Create structure
mkdir -p .ai_cache

# Check Python
if ! command -v python3 &> /dev/null
then
    echo "❌ Error: Python 3 not found."
    exit 1
fi

# Install dependencies
echo "📦 Installing dependencies..."
python3 -m pip install -r .ai_cache/requirements.txt

# Initial sync
echo "🔄 Rebuilding local project memory..."
python3 .ai_cache/update_cache.py

echo "✅ Ready. Add 'Read AI.md' to your agent's initial prompt."
