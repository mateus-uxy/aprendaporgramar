@echo off
setlocal enabledelayedexpansion
title REPARO DEFINITIVO - CodeForge
color 0c

echo ============================================================
echo   REPARO DEFINITIVO: LIMPANDO FANTASMAS E REINICIANDO
echo ============================================================
echo.

:: 1. Matar TODOS os processos que podem estar causando conflito
echo [1/4] Finalizando processos antigos (Python, Node, Cloudflare)...
taskkill /F /IM python.exe /T >nul 2>&1
taskkill /F /IM node.exe /T >nul 2>&1
taskkill /F /IM cloudflared.exe /T >nul 2>&1
timeout /t 2 >nul

:: 2. Limpar Banco de Dados para garantir consistencia
echo [2/4] Resetando base de dados local...
cd /d "%~dp0"
if exist sql_app.db del sql_app.db
if exist backend\sql_app.db del backend\sql_app.db
timeout /t 1 >nul

:: 3. Iniciar o sistema CORRETO (Python)
echo [3/4] Iniciando Servidor Python Oficial...
start "BACKEND_OFICIAL" /d backend cmd /k "python -m uvicorn main:app --host 0.0.0.0 --port 8001"
timeout /t 5 >nul

echo [4/4] Iniciando Proxy de Acesso...
start "PROXY_OFICIAL" cmd /k "python proxy_server.py"
timeout /t 3 >nul

echo.
echo ============================================================
echo   SISTEMA REINICIADO COM SUCESSO!
echo ============================================================
echo.
echo 1. Use o link: http://localhost:8090
echo 2. Pressione CTRL+F5 no navegador se o texto antigo persistir.
echo 3. O Mentor deve responder com: "MESTRE SUPREMO (IA REAL)"
echo.
pause
exit
