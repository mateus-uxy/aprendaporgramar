Set WshShell = CreateObject("WScript.Shell")
strPath = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)
WshShell.CurrentDirectory = strPath

' Limpar qualquer resíduo antes de ligar
WshShell.Run "cmd /c taskkill /F /IM python.exe /T", 0, True

' Iniciar o Backend
' Usamos 'python' pois é o padrão detectado no sistema do usuário
WshShell.Run "cmd /c cd backend && python -m uvicorn main:app --host 0.0.0.0 --port 8001", 0, False

WScript.Sleep 4000

' Iniciar o Frontend Proxy
WshShell.Run "cmd /c python proxy_server.py", 0, False

WScript.Sleep 2000
WshShell.Run "http://localhost:8090"

Set WshShell = Nothing
