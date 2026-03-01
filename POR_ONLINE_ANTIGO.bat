@echo off
title PyLearn - COLOCAR ONLINE (Antigo)
echo ===================================================
echo   PROJETO ANTIGO - MODO ONLINE (CLOUDFLARE)
echo ===================================================
echo.
echo Seu site ANTIGO estara acessivel pelo link abaixo (Porta 8090)
echo.
"..\\aprendajava\\cloudflared.exe" tunnel --url http://localhost:8090
pause
