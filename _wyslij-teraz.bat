@echo off
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0wyslij-na-github.ps1" -Opis "Strony Wolomin i Radzymin rozbudowane, linki do miast, archiwum aktualnosci, krotsze tytuly" -BezPauzy > "%~dp0strona\ostatnie-wysylanie.txt" 2>&1
