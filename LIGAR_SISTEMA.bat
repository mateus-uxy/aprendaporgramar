@echo off
color 0b
title Central de Partida - PyLearn

echo ============================================================
echo   COMO VOCE DESEJA INICIAR O PYLEARN?
echo ============================================================
echo.
echo [1] MODO NORMAL (Com janelas pretas abertas - seguro para ver erros)
echo [2] MODO SILENCIOSO (Tudo roda escondido no fundo - Desktop limpo)
echo [3] MODO REPARO (Limpa erros de porta e restaura as Trilhas/Planos)
echo.
set /p choice="Escolha uma opcao (1, 2 ou 3): "

if "%choice%"=="1" (
    call start_pylearn.bat
)
if "%choice%"=="2" (
    start rodar_em_segundo_plano.vbs
    echo Ligando em segundo plano...
    timeout /t 3
    exit
)
if "%choice%"=="3" (
    echo Iniciando reparo automatico...
    python SUPER_FIX.py
    pause
    exit
)
