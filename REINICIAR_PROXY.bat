@echo off
title PyLearn - Reiniciando Proxy
echo Parando processo na porta 8090...
for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":8090" ^| findstr LISTENING') do (
    taskkill /F /PID %%a >nul 2>&1
)
timeout /t 2 >nul
echo Reiniciando proxy...
start /B cmd /c "cd /d %~dp0 && python proxy_server.py"
echo.
echo Pronto! Acesse http://localhost:8090
timeout /t 3
exit
