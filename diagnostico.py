import socket
import os
import sys

def check_port(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(('127.0.0.1', port)) == 0

ports = {8001: "Backend", 8090: "Frontend Proxy", 8003: "CodeForge Backend", 8080: "CodeForge Frontend"}

print("=== DIAGNÓSTICO DE REDE (Aprenda Programar) ===")
for port, name in ports.items():
    status = "OCUPADA" if check_port(port) else "LIVRE"
    print(f"Porta {port} ({name}): {status}")

db_path = "sql_app.db"
if os.path.exists(db_path):
    print(f"\nBanco de dados '{db_path}': ENCONTRADO")
else:
    # Check inside backend folder too
    db_path = os.path.join("backend", "sql_app.db")
    if os.path.exists(db_path):
        print(f"\nBanco de dados '{db_path}': ENCONTRADO")
    else:
        print(f"\nBanco de dados: NÃO ENCONTRADO")

print("\n=== VERIFICAÇÃO DE CONFIGURAÇÃO ===")
try:
    with open("proxy_server.py", "r") as f:
        content = f.read()
        if "BACKEND_PORT = 8001" in content:
            print("[OK] Proxy configurado para falar com Backend na 8001")
        else:
            print("[!!!] Proxy NÃO está na 8001")
            
        if "PORT = 8090" in content:
            print("[OK] Proxy configurado para rodar na 8090")
except Exception as e:
    print(f"Erro ao ler proxy_server.py: {e}")

try:
    with open("start_pylearn.bat", "r") as f:
        content = f.read()
        if "--port 8001" in content:
            print("[OK] Script de inicialização configurado para Backend 8001")
        if "localhost:8090" in content:
            print("[OK] Script de inicialização configurado para Frontend 8090")
except Exception as e:
    print(f"Erro ao ler start_pylearn.bat: {e}")
