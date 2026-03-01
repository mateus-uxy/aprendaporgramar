@echo off
setlocal enabledelayedexpansion
title REINICIAR SISTEMA - CodeForge
color 0b

echo ============================================================
echo   REINICIANDO SISTEMA (SEM RESET DE BANCO)
echo ============================================================
echo.

:: 1. Matar processos Python antigos
echo [1/2] Limpando processos fantasmas...
taskkill /F /IM python.exe /T >nul 2>&1
timeout /t 2 >nul

:: 2. Iniciar o sistema com as novas rotas
echo [2/2] Iniciando Servidores...
cd /d "%~dp0"

:: Backend (porta 8001)
start "BACKEND" /d backend cmd /k "python -m uvicorn main:app --host 0.0.0.0 --port 8001"
timeout /t 5 >nul

:: Proxy/Frontend (porta 8090)
start "PROXY" cmd /k "python proxy_server.py"
timeout /t 2 >nul

echo.
echo ============================================================
echo   SISTEMA REINICIADO!
echo ============================================================
echo.
echo Pressione CTRL+F5 no seu navegador para atualizar o cache.
timeout /t 5
exit
