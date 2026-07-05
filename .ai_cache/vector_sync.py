import os
import fnmatch

try:
    import chromadb
except ImportError:
    chromadb = None

try:
    import pathspec
except ImportError:
    pathspec = None

# --- CONFIGURATION ---
DB_DIR = ".ai_cache"
VECTOR_DB_NAME = "vector_db"
VECTOR_DB_PATH = os.path.join(DB_DIR, VECTOR_DB_NAME)
COLLECTION_NAME = "project_files"

def get_ignore_spec():
    ignore_files = [".gitignore", ".claudeignore", ".geminiignore"]
    patterns = [
        ".git/",
        ".venv/",
        ".ai_cache/project_context.db",
        ".ai_cache/vector_db/",
        ".ai_cache/__pycache__/",
        "*.png",
        "*.jpg",
        "*.jpeg",
        "*.pdf",
        "*.DS_Store",
        "node_modules/",
        "DerivedData/",
    ]
    for f in ignore_files:
        if os.path.exists(f):
            with open(f, "r") as fh:
                patterns.extend(fh.readlines())
    patterns = [p.strip() for p in patterns if p.strip() and not p.strip().startswith("#")]
    if pathspec:
        return pathspec.PathSpec.from_lines('gitwildmatch', patterns)
    return patterns

def should_ignore(spec, rel_path):
    rel_path = rel_path.replace(os.sep, "/")
    if hasattr(spec, "match_file"):
        return spec.match_file(rel_path)
    for pattern in spec:
        p = pattern.rstrip("/")
        if pattern.endswith("/") and (rel_path == p or rel_path.startswith(p + "/")):
            return True
        if fnmatch.fnmatch(rel_path, pattern) or fnmatch.fnmatch(os.path.basename(rel_path), pattern):
            return True
    return False

def chunk_text(text, size=1000, overlap=100):
    chunks = []
    for i in range(0, len(text), size - overlap):
        chunks.append(text[i:i + size])
    return chunks

def sync_vector_db():
    if chromadb is None:
        print("Vector sync skipped: chromadb is not installed. Keyword search fallback is still available.")
        return

    if not os.path.exists(DB_DIR):
        os.makedirs(DB_DIR)
        
    client = chromadb.PersistentClient(path=VECTOR_DB_PATH)
    collection = client.get_or_create_collection(name=COLLECTION_NAME)
    
    spec = get_ignore_spec()
    indexed_count = 0
    
    for root, dirs, files in os.walk("."):
        rel_root = os.path.relpath(root, ".")
        if rel_root != "." and should_ignore(spec, rel_root + "/"):
            dirs[:] = []
            continue

        for file in files:
            rel_path = os.path.join(rel_root, file)
            if should_ignore(spec, rel_path):
                continue
            
            full_path = os.path.join(root, file)
            try:
                with open(full_path, "r", errors="ignore") as f:
                    content = f.read()
                
                if not content.strip():
                    continue
                
                chunks = chunk_text(content)
                ids = [f"{rel_path}_{i}" for i in range(len(chunks))]
                metadatas = [{"path": rel_path, "chunk": i} for i in range(len(chunks))]
                
                collection.upsert(
                    documents=chunks,
                    metadatas=metadatas,
                    ids=ids
                )
                indexed_count += 1
            except Exception as e:
                print(f"Error indexing {rel_path}: {e}")

    print(f"Vector sync complete. Total files indexed: {indexed_count}")

if __name__ == "__main__":
    sync_vector_db()
