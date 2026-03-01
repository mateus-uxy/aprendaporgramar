@echo off
echo INICIANDO DEBUG DO BACKEND...
cd backend
python -m uvicorn main:app --host 0.0.0.0 --port 8001 > ..\backend_erro.log 2>&1
echo Se a janela fechar, verifique o arquivo backend_erro.log
pause
