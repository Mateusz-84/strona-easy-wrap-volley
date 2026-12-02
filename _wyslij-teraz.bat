@echo off
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0wyslij-na-github.ps1" -Opis "Akademia: formularz jak wczesniej + Skad wie i Kiedy start" -BezPauzy > "%~dp0strona\ostatnie-wysylanie.txt" 2>&1
