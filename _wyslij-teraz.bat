@echo off
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0wyslij-na-github.ps1" -Opis "Nowa strona glowna (dzielone hero), biznes.html zamiast sponsorzy.html, prostszy formularz Akademii" -BezPauzy > "%~dp0strona\ostatnie-wysylanie.txt" 2>&1
