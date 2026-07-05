import sys
import os
import fnmatch

try:
    import chromadb
except ImportError:
    chromadb = None

DB_DIR = ".ai_cache"
VECTOR_DB_NAME = "vector_db"
VECTOR_DB_PATH = os.path.join(DB_DIR, VECTOR_DB_NAME)
COLLECTION_NAME = "project_files"
MEMORY_FILE = "AI_LOOKUP_MEMORY.md"

IGNORE_PATTERNS = [
    ".git/",
    ".venv/",
    ".ai_cache/project_context.db",
    ".ai_cache/vector_db/",
    ".ai_cache/__pycache__/",
    "node_modules/",
    "DerivedData/",
    "*.png",
    "*.jpg",
    "*.jpeg",
    "*.pdf",
    "*.db",
    "*.DS_Store",
]

def should_ignore(rel_path):
    rel_path = rel_path.replace(os.sep, "/")
    for pattern in IGNORE_PATTERNS:
        p = pattern.rstrip("/")
        if pattern.endswith("/") and (rel_path == p or rel_path.startswith(p + "/")):
            return True
        if fnmatch.fnmatch(rel_path, pattern) or fnmatch.fnmatch(os.path.basename(rel_path), pattern):
            return True
    return False

def keyword_search(query, n_results=5):
    terms = [t.lower() for t in query.split() if t.strip()]
    matches = []
    for root, dirs, files in os.walk("."):
        rel_root = os.path.relpath(root, ".")
        if rel_root != "." and should_ignore(rel_root + "/"):
            dirs[:] = []
            continue
        for file in files:
            rel_path = os.path.join(rel_root, file)
            if should_ignore(rel_path):
                continue
            try:
                with open(os.path.join(root, file), "r", errors="ignore") as fh:
                    text = fh.read()
            except Exception:
                continue
            low = text.lower()
            score = sum(low.count(t) for t in terms)
            if score <= 0:
                continue
            snippet = ""
            for line in text.splitlines():
                if any(t in line.lower() for t in terms):
                    snippet = line.strip()
                    break
            matches.append((score, rel_path, snippet))

    matches.sort(reverse=True)
    print(f"\n--- Keyword Search Results for: '{query}' ---")
    for i, (score, path, snippet) in enumerate(matches[:n_results], 1):
        print(f"\n[{i}] File: {path} (Score: {score})")
        print(f"    Snippet: {snippet[:240]}...")

def saved_memory_search(query, n_results=3):
    if not os.path.exists(MEMORY_FILE):
        return False

    terms = [t.lower() for t in query.split() if t.strip()]
    if not terms:
        return False

    with open(MEMORY_FILE, "r", errors="ignore") as fh:
        text = fh.read()

    entries = []
    for block in re_split_memory_entries(text):
        low = block.lower()
        score = sum(low.count(t) for t in terms)
        if score <= 0:
            continue
        title = block.splitlines()[0].strip()
        snippet = " ".join(block.splitlines()[1:]).strip()[:260]
        entries.append((score, title, snippet))

    if not entries:
        return False

    entries.sort(reverse=True)
    print(f"\n--- Saved Lookup Memory for: '{query}' ---")
    for i, (score, title, snippet) in enumerate(entries[:n_results], 1):
        print(f"\n[{i}] {title} (Score: {score})")
        print(f"    {snippet}...")
    return True

def re_split_memory_entries(text):
    blocks = []
    current = []
    for line in text.splitlines():
        if line.startswith("## "):
            if current:
                blocks.append("\n".join(current))
            current = [line[3:]]
        elif current:
            current.append(line)
    if current:
        blocks.append("\n".join(current))
    return blocks

def search(query, n_results=5):
    saved_memory_search(query)

    if chromadb is None:
        print("chromadb is not installed; using keyword fallback.")
        keyword_search(query, n_results)
        return

    if not os.path.exists(VECTOR_DB_PATH):
        print(f"Vector DB not found at {VECTOR_DB_PATH}; using keyword fallback.")
        keyword_search(query, n_results)
        return

    client = chromadb.PersistentClient(path=VECTOR_DB_PATH)
    try:
        collection = client.get_collection(name=COLLECTION_NAME)
    except Exception:
        print("Vector collection not found; using keyword fallback.")
        keyword_search(query, n_results)
        return
    
    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )
    
    print(f"\n--- Semantic Search Results for: '{query}' ---")
    for i in range(len(results['documents'][0])):
        doc = results['documents'][0][i]
        meta = results['metadatas'][0][i]
        dist = results['distances'][0][i]
        relevance = max(0, 1 - dist)
        print(f"\n[{i+1}] File: {meta['path']} (Match: {relevance:.2%})")
        snippet = doc.replace('\n', ' ')[:200]
        print(f"    Snippet: {snippet}...")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 .ai_cache/search_cache.py 'your search query'")
    else:
        search(sys.argv[1])
