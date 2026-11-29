@echo off
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0wyslij-na-github.ps1" -Opis "Baner Akademii na stronach druzyny, strona Radzymin, zasiegi na stronie sponsorow" -BezPauzy > "%~dp0strona\ostatnie-wysylanie.txt" 2>&1
