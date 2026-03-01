import sys
import os
import traceback

print("=== INICIALIZADOR DE DIAGNÓSTICO DO BACKEND ===")

try:
    print("1. Ajustando caminhos...")
    backend_dir = os.path.join(os.getcwd(), "backend")
    if not os.path.exists(backend_dir):
        print(f"ERRO: Pasta 'backend' nao encontrada em {os.getcwd()}")
        sys.exit(1)
    
    sys.path.append(backend_dir)
    os.chdir(backend_dir)
    print(f"Diretorio atual: {os.getcwd()}")

    print("2. Testando importação dos módulos...")
    try:
        import main
        print("[OK] Módulo 'main' importado com sucesso.")
    except Exception as e:
        print("\n!!! ERRO AO IMPORTAR 'main.py' !!!")
        traceback.print_exc()
        sys.exit(1)

    print("3. Tentando iniciar Uvicorn manualmente...")
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8001, log_level="debug")

except Exception as e:
    print("\n!!! ERRO FATAL NO INICIALIZADOR !!!")
    traceback.print_exc()
    input("\nPressione Enter para fechar...")
