@echo off
setlocal enabledelayedexpansion
title PyLearn - Inicializador Robusto
color 0b

echo ============================================================
echo   INICIALIZANDO SISTEMA PYLEARN (MODO ROBUSTO)
echo ============================================================
echo.

:: 1. Garantir diretorio correto
cd /d "%~dp0"

:: 2. Verificar Python
python --version >nul 2>&1
if !errorlevel! neq 0 (
    echo [ERRO] Python nao encontrado no PATH! 
    echo Tentando comando 'py'...
    py --version >nul 2>&1
    if !errorlevel! eq 0 (
        set PYTHON_CMD=py
    ) else (
        echo [ERRO FATAL] Python nao estah instalado ou configurado.
        pause
        exit /b 1
    )
) else (
    set PYTHON_CMD=python
)

:: 3. Limpar portas se necessario (opcional, mas evita erros)
echo [1/3] Verificando se portas ja estao ocupadas...
netstat -ano | findstr :8001 >nul
if !errorlevel! eq 0 (
    echo [AVISO] Porta 8001 ja em uso. Tentando prosseguir...
)
netstat -ano | findstr :8090 >nul
if !errorlevel! eq 0 (
    echo [AVISO] Porta 8090 ja em uso. O sistema ja pode estar rodando.
    echo Se o site nao abrir, feche as outras janelas pretas e tente de novo.
)

:: 4. Iniciar Backend
echo [2/3] Iniciando Backend na porta 8001...
start "PyLearn Backend" /d backend cmd /k "%PYTHON_CMD% -m uvicorn main:app --host 0.0.0.0 --port 8001"

:: Aguarda o backend
timeout /t 5 /nobreak >nul

:: 5. Iniciar Proxy/Frontend
echo [3/3] Iniciando Frontend na porta 8090...
start "PyLearn Frontend" cmd /k "%PYTHON_CMD% proxy_server.py"

echo.
echo ============================================================
echo   SISTEMA INICIADO!
echo ============================================================
echo.
echo - Interno: http://localhost:8090
echo - Externo: https://pirilampotecnologia.shop
echo.
echo Dica: Nao feche as janelas pretas que abriram.
timeout /t 5
exit
