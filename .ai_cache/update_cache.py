import sqlite3
import hashlib
import os
import subprocess
import sys
import fnmatch

try:
    import pathspec
except ImportError:
    pathspec = None

# --- CONFIGURATION ---
DB_DIR = ".ai_cache"
DB_NAME = "project_context.db"
DB_PATH = os.path.join(DB_DIR, DB_NAME)
PROJECT_ROOT = "."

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

def get_file_hash(path):
    hasher = hashlib.md5()
    with open(path, "rb") as f:
        buf = f.read()
        hasher.update(buf)
    return hasher.hexdigest()

def init_db():
    if not os.path.exists(DB_DIR):
        os.makedirs(DB_DIR)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS file_cache (
            path TEXT PRIMARY KEY,
            hash TEXT,
            last_modified REAL,
            summary TEXT
        )
    ''')
    conn.commit()
    return conn

def update_cache():
    conn = init_db()
    cursor = conn.cursor()
    spec = get_ignore_spec()
    
    updated_count = 0
    total_count = 0

    for root, dirs, files in os.walk(PROJECT_ROOT):
        rel_root = os.path.relpath(root, PROJECT_ROOT)
        if rel_root != "." and should_ignore(spec, rel_root + "/"):
            dirs[:] = [] # skip this directory
            continue

        for file in files:
            rel_path = os.path.join(rel_root, file)
            if should_ignore(spec, rel_path):
                continue
            
            total_count += 1
            full_path = os.path.join(root, file)
            try:
                current_hash = get_file_hash(full_path)
                mtime = os.path.getmtime(full_path)
                
                cursor.execute("SELECT hash FROM file_cache WHERE path = ?", (rel_path,))
                row = cursor.fetchone()
                
                if not row or row[0] != current_hash:
                    cursor.execute('''
                        INSERT OR REPLACE INTO file_cache (path, hash, last_modified)
                        VALUES (?, ?, ?)
                    ''', (rel_path, current_hash, mtime))
                    updated_count += 1
            except Exception as e:
                print(f"Error processing {rel_path}: {e}")

    conn.commit()
    conn.close()
    
    if updated_count > 0:
        print(f"Changes detected. Syncing semantic memory...")
        try:
            script_path = os.path.join(DB_DIR, "vector_sync.py")
            if os.path.exists(script_path):
                subprocess.run([sys.executable, script_path], check=False)
        except Exception as e:
            print(f"Vector sync failed: {e}")

    print(f"Cache update complete. Total files: {total_count}, Updated: {updated_count}")

if __name__ == "__main__":
    update_cache()
