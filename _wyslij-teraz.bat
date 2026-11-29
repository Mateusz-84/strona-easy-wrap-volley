@echo off
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0wyslij-na-github.ps1" -Opis "Nowe poradniki, poprawione tytuly wg Search Console, jeden adres strony glownej" -BezPauzy > "%~dp0strona\ostatnie-wysylanie.txt" 2>&1
