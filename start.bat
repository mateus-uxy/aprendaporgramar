@echo off
:: Script de Inicialização Automatizada - PyLearn
:: Este script tenta rodar como Admin automaticamente

:: Tenta auto-elevação
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo [INFO] Solicitando permissao de Administrador...
    powershell -Command "Start-Process -FilePath '%0' -Verb RunAs"
    exit /b
)

:: Garante que o diretório de trabalho seja a pasta do script
cd /d "%~dp0"

echo.
echo ============================================================
echo   INICIALIZANDO SISTEMA PYLEARN
echo ============================================================
echo.

:: 1. Liberar portas no Firewall (chamando o script que criamos)
echo [1/3] Verificando portas do Firewall...
call liberar_portas.bat

:: 2. Iniciar Servidores Localmente (Sem Docker)
echo.
echo [2/3] Iniciando servidores locais...

:: Inicia o Backend
echo Criando janela para o BACKEND (Porta 8001)...
start "PyLearn Backend" /d backend cmd /k "python -m uvicorn main:app --host 0.0.0.0 --port 8001"

:: Aguarda uns segundos pro backend subir
timeout /t 5 /nobreak >nul

:: Inicia o Proxy/Frontend
echo Criando janela para o FRONTEND (Porta 8090)...
start "PyLearn Frontend" cmd /k "python proxy_server.py"

:: 3. Abrir o navegador
echo.
echo [3/3] Abrindo o PyLearn no seu navegador (Porta 8090)...
timeout /t 2 /nobreak >nul
start http://localhost:8090

echo.
echo ============================================================
echo   TUDO PRONTO! O SISTEMA ESTA RODANDO.
echo ============================================================
echo.
echo - Frontend (Site): http://localhost:8090
echo - Backend (API): http://localhost:8001/docs
echo.
echo Mantenha as janelas pretas abertas para o sistema funcionar.
echo.
pause
