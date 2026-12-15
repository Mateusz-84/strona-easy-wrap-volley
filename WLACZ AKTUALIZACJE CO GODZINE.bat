@echo off
rem Jednorazowe wlaczenie: komputer co godzine (8:07-23:07) prosi GitHuba o aktualizacje strony.
rem Wylaczenie: powershell -File aktualizacja-z-komputera.ps1 -Wylacz
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0aktualizacja-z-komputera.ps1" -Ustaw
pause
