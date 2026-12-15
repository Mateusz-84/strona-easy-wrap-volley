' Uruchamia aktualizacje strony w tle, bez migajacego okna (wywoluje je Harmonogram zadan)
Set sh = CreateObject("WScript.Shell")
folder = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)
sh.Run "powershell.exe -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File """ & folder & "\aktualizacja-z-komputera.ps1""", 0, False
