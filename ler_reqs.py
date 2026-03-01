import os

def read_log(path):
    for encoding in ['utf-16', 'utf-16le', 'utf-8', 'latin-1']:
        try:
            with open(path, 'r', encoding=encoding) as f:
                print(f.read())
                return
        except Exception:
            continue
    print(f"Failed to read {path}")

read_log(os.path.join("backend", "requirements.txt"))
