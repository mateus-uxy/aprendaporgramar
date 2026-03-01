@echo off
color 0b
title Instalador e Inicializador - PyLearn

echo==========================================================
echo         BEM-VINDO A PLATAFORMA DE ENSINO PYLEARN!
echo==========================================================
echo Apoiado por: DEV.Mateus
echo.
echo Procurando Python no sistema...

python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERRO FATAL] Python nao foi encontrado no seu computador!
    echo Por favor baixe a versao mais recente em: python.org
    echo Nao se esqueca de marcar a caixa "Add Python to PATH" durante a instalacao!
    pause
    exit /b
)

echo.
echo [1/3] Preparando bibliotecas... (Isso pode demorar um pouco na primeira vez)
pip install -r requirements.txt --quiet
if %errorlevel% neq 0 (
    echo [AVISO] Houve um problema instalando os pacotes. Execute como administrador.
    pause
)

echo.
echo [2/3] Garantindo Banco de Dados local pronto e configurado livre de erros...
cd backend
python -c "from database import Base, engine; Base.metadata.create_all(bind=engine)"
cd ..

echo.
echo [3/3] Iniciando os motores reais (Backend Servidor e Painel Frontend em Nuvem Local)...
echo ==========================================================
echo O Servidor ficará rodando nesta tela! Para fechar o site, basta fechar o CMD negro.
echo ==========================================================
echo.
echo INICIANDO BACKEND (PORTA 8001)...
start "Backend - FastAPI" cmd /k "cd backend && uvicorn main:app --host 0.0.0.0 --port 8001"

echo INICIANDO FRONTEND PROXY DE ARQUIVOS LOCAIS...
start "Frontend - Servidor" cmd /k "python proxy_server.py"

echo.
echo Pressione qualquer tecla para abrir a Plataforma PyLearn no seu navegador.
pause
start http://localhost:8090
