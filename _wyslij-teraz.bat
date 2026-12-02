@echo off
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0wyslij-na-github.ps1" -Opis "Strona dla firm: nowe sekcje, formularz sponsora, analityka, kontrast, dokumentacja" -BezPauzy > "%~dp0strona\ostatnie-wysylanie.txt" 2>&1
