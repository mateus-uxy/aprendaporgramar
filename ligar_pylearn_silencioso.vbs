Set WshShell = CreateObject("WScript.Shell")
' Executa o bat de inicializacao de forma escondida
WshShell.Run chr(34) & "start_pylearn.bat" & chr(34), 0
Set WshShell = Nothing
