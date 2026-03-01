import os

def read_log(path):
    if not os.path.exists(path):
        print(f"File not found: {path}")
        return
    
    # Try different encodings
    for encoding in ['utf-16', 'utf-16le', 'utf-8', 'latin-1']:
        try:
            with open(path, 'r', encoding=encoding) as f:
                content = f.read()
                print(f"--- CONTENT ({encoding}) ---")
                print(content)
                return
        except Exception:
            continue
    print(f"Could not read {path} with common encodings.")

log_path = os.path.join("backend", "backend_start.log")
read_log(log_path)
