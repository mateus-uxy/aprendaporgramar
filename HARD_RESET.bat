@echo off
color 0c
title FORMA FINAL - RESET TOTAL
echo ============================================================
echo   EXECUTANDO RESET TOTAL DA FORJA (MODO AGRESSIVO)
echo ============================================================
echo.
echo [1/4] Derrubando todos os processos Python...
taskkill /F /IM python.exe /T 2>nul
taskkill /F /IM cloudflared.exe /T 2>nul
timeout /t 2 /nobreak >nul

echo [2/4] Limpando cache de banco de dados...
del /f /q backend\sql_app.db 2>nul
del /f /q backend\pylearn.db 2>nul

echo [3/4] Iniciando Backend com Nova Versao...
start "BACKEND - MESTRE DA FORJA" /d backend cmd /k "python -m uvicorn main:app --host 0.0.0.0 --port 8001"
timeout /t 5 /nobreak >nul

echo [4/4] Iniciando Proxy e Abrindo Site...
start "PROXY - PORTAL" cmd /k "python proxy_server.py"
timeout /t 3 /nobreak >nul

start http://localhost:8090

echo.
echo ============================================================
echo   SISTEMA REINICIADO COM SUCESSO!
echo   USE CTRL+F5 NO NAVEGADOR PARA LIMPAR O CACHE!
echo ============================================================
pause
