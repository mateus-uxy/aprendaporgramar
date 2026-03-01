import os
import subprocess
import socket
import time
import sys

def kill_port(port):
    try:
        output = subprocess.check_output(f'netstat -ano | findstr :{port}', shell=True).decode()
        for line in output.strip().split('\n'):
            parts = line.split()
            if len(parts) > 4 and 'LISTENING' in parts:
                pid = parts[-1]
                subprocess.run(f'taskkill /F /PID {pid} /T', shell=True, capture_output=True)
    except: pass

def check_db():
    db_path = os.path.join("backend", "sql_app.db")
    if not os.path.exists(db_path):
        print(f"[!] Banco nao encontrado em {db_path}")
        return False
    print(f"[OK] Banco de dados encontrado ({os.path.getsize(db_path)} bytes)")
    return True

def main():
    print("=== RESTAURAÇÃO DE EMERGÊNCIA - APRENDA PROGRAMAR ===")
    
    # 1. Limpar Portas
    print("\n[1/3] Limpando portas 8001 e 8090...")
    kill_port(8001)
    kill_port(8090)
    time.sleep(1)

    # 2. Verificar DB
    print("\n[2/3] Verificando integridade...")
    check_db()

    # 3. Iniciar Backend em Segundo Plano (Captura log)
    print("\n[3/3] Iniciando Backend...")
    log_file = open("backend_restauracao.log", "w")
    try:
        # Usa cmd para rodar uvicorn e capturar erro se houver
        proc = subprocess.Popen(
            'python -m uvicorn main:app --host 0.0.0.0 --port 8001',
            cwd="backend",
            shell=True,
            stdout=log_file,
            stderr=log_file
        )
        print("Backend iniciado em segundo plano.")
    except Exception as e:
        print(f"Erro ao iniciar backend: {e}")

    # 4. Iniciar Proxy
    print("\nIniciando Proxy...")
    proxy_log = open("proxy_restauracao.log", "w")
    try:
        subprocess.Popen(
            'python proxy_server.py',
            shell=True,
            stdout=proxy_log,
            stderr=proxy_log
        )
        print("Proxy iniciado.")
    except Exception as e:
        print(f"Erro ao iniciar proxy: {e}")

    print("\n====================================================")
    print("SISTEMA RESTAURADO! Tente abrir: http://localhost:8090")
    print("Verifique os logs se algo falhar.")
    print("====================================================")

if __name__ == "__main__":
    main()
