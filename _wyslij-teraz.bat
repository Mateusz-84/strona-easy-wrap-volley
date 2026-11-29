@echo off
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0wyslij-na-github.ps1" -Opis "Sponsorzy: widoczny adres e-mail i przycisk kopiowania" -BezPauzy > "%~dp0strona\ostatnie-wysylanie.txt" 2>&1
