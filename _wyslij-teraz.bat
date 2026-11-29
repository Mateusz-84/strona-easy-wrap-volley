@echo off
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0wyslij-na-github.ps1" -Opis "Strona glowna: sekcja Akademii i dla firm; Akademia: opinie, pasek zaufania, pola formularza; Dla sponsorow: pakiety i formularz" -BezPauzy > "%~dp0strona\ostatnie-wysylanie.txt" 2>&1
