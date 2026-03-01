@echo off
title FINALIZAR SISTEMA - CodeForge
color 0c

echo ============================================================
echo   FINALIZANDO TODOS OS COMPONENTES DO PYLEARN
echo ============================================================
echo.

echo [1/2] Parando processos Python (Backend e Proxy)...
taskkill /F /IM python.exe /T >nul 2>&1
timeout /t 2 >nul

echo [2/2] Limpando janelas residuais...
taskkill /F /IM cmd.exe /FI "WINDOWTITLE eq PyLearn*" >nul 2>&1
taskkill /F /IM cmd.exe /FI "WINDOWTITLE eq BACKEND*" >nul 2>&1
taskkill /F /IM cmd.exe /FI "WINDOWTITLE eq PROXY*" >nul 2>&1

echo.
echo ============================================================
echo   SISTEMA FINALIZADO COM SUCESSO!
echo ============================================================
echo.
echo Voce ja pode fechar esta janela.
timeout /t 5
exit
