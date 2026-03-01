@echo off
setlocal enabledelayedexpansion
title RESGATE DE EMERGENCIA - CodeForge
color 0b

echo ============================================================
echo   RESGATE TOTAL: RECUPERANDO SISTEMA E BANCO DE DADOS
echo ============================================================
echo.

:: 1. Limpeza Profunda
echo [1/3] Finalizando processos e liberando travas...
taskkill /F /IM python.exe /T >nul 2>&1
taskkill /F /IM cmd.exe /FI "WINDOWTITLE eq PyLearn*" >nul 2>&1
taskkill /F /IM cmd.exe /FI "WINDOWTITLE eq BACKEND*" >nul 2>&1
taskkill /F /IM cmd.exe /FI "WINDOWTITLE eq PROXY*" >nul 2>&1
timeout /t 2 >nul

:: 2. Verificacao de Banco (WAL Mode Ativado)
echo [2/3] Preparando base de dados (WAL Mode)...
cd /d "%~dp0"
:: Remover arquivos SHM e WAL residuais se existirem para evitar corrupcao
if exist backend\sql_app.db-shm del backend\sql_app.db-shm
if exist backend\sql_app.db-wal del backend\sql_app.db-wal

:: 3. Reiniciar em Segundo Plano
echo [3/3] Reiniciando Forja em Modo Silencioso...
start rodar_em_segundo_plano.vbs

echo.
echo ============================================================
echo   RESGATE CONCLUIDO!
echo ============================================================
echo.
echo O site abrira em alguns segundos. 
echo Se o erro persistir, use CTRL+F5 no navegador.
timeout /t 5
exit
