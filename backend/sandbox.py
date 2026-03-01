import os
import sys

base_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(base_dir)

import subprocess
import tempfile
import ast
import os

def allow_code(code: str) -> bool:
    """
    Very basic static analysis to prevent obviously dangerous imports.
    In a real production environment, use a true Sandbox (Docker/WebAssembly).
    """
    try:
        tree = ast.parse(code)
    except (SyntaxError, ValueError):
        return True # let Python handle the syntax error during execution
    
    blocked_imports = {'os', 'sys', 'subprocess', 'pty'}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split('.')[0] in blocked_imports:
                    return False
        elif isinstance(node, ast.ImportFrom):
            # node.module can be None for relative imports like 'from . import x'
            if node.module and node.module.split('.')[0] in blocked_imports:
                return False
    return True

def run_code(code: str, timeout_seconds: int = 5) -> dict:
    if not allow_code(code):
        return {"output": "", "error": "Security Error: Blocked import detected."}

    filename = None
    try:
        # Prepend a mock for input() to prevent hanging in a non-interactive environment
        safe_code = code
        if "input(" in code:
            mock_input = "import builtins\ndef _input(p=''): print(p, end=''); return ''\nbuiltins.input = _input\n"
            safe_code = mock_input + code

        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False, encoding='utf-8') as f:
            f.write("# -*- coding: utf-8 -*-\n")
            f.write(safe_code)
            filename = f.name

        # Use sys.executable to ensure we use the same Python interpreter
        result = subprocess.run(
            [sys.executable, filename],
            capture_output=True,
            text=True,
            encoding='utf-8',
            timeout=timeout_seconds,
            input="", # Provide empty string to stdin to prevent blocking if mock fails
            env={"PYTHONPATH": "", "PYTHONIOENCODING": "utf-8"}
        )
        return {"output": result.stdout, "error": result.stderr}
    except subprocess.TimeoutExpired:
        return {"output": "", "error": f"Timeout Error: Execution exceeded {timeout_seconds} seconds."}
    except Exception as e:
        return {"output": "", "error": str(e)}
    finally:
        if filename and os.path.exists(filename):
            try:
                os.remove(filename)
            except OSError:
                pass
