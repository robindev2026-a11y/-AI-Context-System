import argparse
import datetime as _dt
import os
import re
import subprocess
import sys
from pathlib import Path

MEMORY_FILE = Path("AI_LOOKUP_MEMORY.md")


def normalize_answer(answer):
    return "\n".join(line.rstrip() for line in answer.strip().splitlines()).strip()


def append_entry(query, answer, sources):
    if not MEMORY_FILE.exists():
        MEMORY_FILE.write_text("# AI Lookup Memory\n\n", encoding="utf-8")

    today = _dt.date.today().isoformat()
    safe_query = re.sub(r"\s+", " ", query.strip())
    answer = normalize_answer(answer)
    sources = [s.strip() for s in sources if s.strip()]

    lines = [
        "",
        f"## {today} - {safe_query}",
        "",
        f"Question: {safe_query}",
        "",
        "Answer:",
        answer,
        "",
        "Sources:",
        "",
    ]
    if sources:
        lines.extend([f"- `{source}`" for source in sources])
    else:
        lines.append("- Not recorded")
    lines.append("")

    with MEMORY_FILE.open("a", encoding="utf-8") as fh:
        fh.write("\n".join(lines))

    print(f"Saved lookup memory: {safe_query}")


def update_cache():
    python_bin = sys.executable
    script = Path(".ai_cache/update_cache.py")
    if script.exists():
        subprocess.run([python_bin, str(script)], check=False)


def main():
    parser = argparse.ArgumentParser(description="Save a compact project lookup result.")
    parser.add_argument("--query", required=True, help="Question or lookup topic.")
    parser.add_argument("--answer", required=True, help="Compact durable answer to save.")
    parser.add_argument("sources", nargs="*", help="Source files used.")
    parser.add_argument("--no-update", action="store_true", help="Do not refresh the context cache.")
    args = parser.parse_args()

    append_entry(args.query, args.answer, args.sources)
    if not args.no_update:
        update_cache()


if __name__ == "__main__":
    main()

