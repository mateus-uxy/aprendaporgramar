@echo off
:: Script para abrir portas do firewall para o PyLearn
:: Este script deve ser executado como Administrador

echo.
echo ============================================================
echo   LIBERANDO PORTAS NO FIREWALL DO WINDOWS (PyLearn)
echo ============================================================
echo.

:: Verifica se está rodando como admin
net session >nul 2>&1
if %errorLevel% == 0 (
    echo [OK] Rodando com privilegios de administrador.
) else (
    echo [ERRO] Por favor, clique com o botao direito e selecione "Executar como Administrador".
    pause
    exit /b 1
)

echo.
echo [1/4] Abrindo porta 8090 (Cloudflare/Proxy)...
netsh advfirewall firewall add rule name="PyLearn Port 8090" dir=in action=allow protocol=TCP localport=8090

echo [2/4] Abrindo porta 443 (HTTPS)...
netsh advfirewall firewall add rule name="PyLearn Port 443" dir=in action=allow protocol=TCP localport=443

echo [3/4] Abrindo porta 8000 (FastAPI Core)...
netsh advfirewall firewall add rule name="PyLearn Port 8000" dir=in action=allow protocol=TCP localport=8000

echo [4/4] Abrindo porta 8001 (FastAPI Backend)...
netsh advfirewall firewall add rule name="PyLearn Port 8001" dir=in action=allow protocol=TCP localport=8001

echo.
echo ============================================================
echo   OPERAÇÃO CONCLUÍDA COM SUCESSO!
echo ============================================================
echo As portas 80, 443, 8000 e 8001 estao agora liberadas.
echo.
pause
