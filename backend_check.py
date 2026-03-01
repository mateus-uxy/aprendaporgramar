import sys
import os

print("=== CHECKING PYTHON PATH ===")
print(sys.executable)
print(sys.version)

print("\n=== CHECKING DEPENDENCIES ===")
deps = [
    "fastapi", "uvicorn", "sqlalchemy", "pydantic", 
    "passlib", "jose", "mercadopago", "multipart"
]

missing = []
for dep in deps:
    try:
        if dep == "jose":
            import jose
        elif dep == "multipart":
            import multipart
        else:
            __import__(dep)
        print(f"[OK] {dep} is installed")
    except ImportError:
        print(f"[!!] {dep} is MISSING")
        missing.append(dep)

if missing:
    print(f"\nMissing: {', '.join(missing)}")
    print("Run: pip install " + " ".join(missing))
else:
    print("\n[SUCCESS] All core dependencies found.")

print("\n=== CHECKING MODULES IN BACKEND FOLDER ===")
backend_dir = os.path.join(os.getcwd(), "backend")
if os.path.exists(backend_dir):
    files = os.listdir(backend_dir)
    required = ["main.py", "models.py", "schemas.py", "auth.py", "database.py", "sandbox.py"]
    for f in required:
        if f in files:
            print(f"[OK] {f} found")
        else:
            print(f"[!!] {f} is MISSING in backend/")
else:
    print("[!!] backend/ directory not found!")
