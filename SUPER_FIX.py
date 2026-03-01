import os
import subprocess
import time
import sys
import sqlite3

def kill_port(port):
    try:
        output = subprocess.check_output(f'netstat -ano | findstr :{port}', shell=True).decode()
        for line in output.strip().split('\n'):
            parts = line.split()
            if len(parts) > 4 and 'LISTENING' in parts:
                pid = parts[-1]
                subprocess.run(f'taskkill /F /PID {pid} /T', shell=True, capture_output=True)
    except: pass

def fix_database():
    db_path = os.path.join("backend", "sql_app.db")
    if os.path.exists(db_path):
        print(f"Limpando banco de dados para reinicialização total...")
        try:
            os.remove(db_path)
            print("[OK] Banco de dados removido. O Backend irá recriá-lo no próximo boot.")
        except Exception as e:
            print(f"[!] Erro ao remover banco (pode estar em uso): {e}")

def main():
    print("=== INICIANDO CONSERTO TOTAL (MODO AUTÔNOMO) ===")
    
    # Mudar para o diretório do script
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    # 1. Matar processos antigos
    print("Limpando processos antigos...")
    kill_port(8001)
    kill_port(8090)
    time.sleep(1)

    # 2. Fix Database
    fix_database()

    # 3. Ligar Backend
    print("Iniciando Backend...")
    # Usamos o python que rodou este script
    python_exe = sys.executable
    subprocess.Popen(
        f'"{python_exe}" -m uvicorn main:app --host 0.0.0.0 --port 8001',
        cwd="backend",
        shell=True,
        creationflags=0x00000010 # CREATE_NEW_CONSOLE
    )

    # 4. Ligar Proxy
    print("Iniciando Proxy...")
    subprocess.Popen(
        f'"{python_exe}" proxy_server.py',
        shell=True,
        creationflags=0x00000010 # CREATE_NEW_CONSOLE
    )

    print("\n====================================================")
    print("FEITO! O sistema foi limpo, o banco foi corrigido e")
    print("as novas janelas pretas estao abrindo agora.")
    print("====================================================")
    print("\nAbra: http://localhost:8090")
    time.sleep(5)

if __name__ == "__main__":
    main()
