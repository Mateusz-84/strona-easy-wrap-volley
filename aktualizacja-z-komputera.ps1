# =====================================================================
#  AKTUALIZACJA STRONY Z TEGO KOMPUTERA (co godzinę)
# ---------------------------------------------------------------------
#  GitHub sam uruchamia aktualizację tylko 1–3 razy na dobę. Ten skrypt
#  prosi GitHuba o aktualizację (wyniki, tabela, godziny, posty z FB),
#  gdy komputer jest włączony. Działa przez zalogowane narzędzie „gh”,
#  bez haseł w plikach.
#
#  Jednorazowe włączenie (tworzy zadanie w Harmonogramie zadań Windows):
#      kliknij dwa razy „WLACZ AKTUALIZACJE CO GODZINE.bat”
#  Wyłączenie:
#      powershell -File aktualizacja-z-komputera.ps1 -Wylacz
#  Co się działo: plik aktualizacja-z-komputera.log (w tym folderze)
# =====================================================================
param([switch]$Ustaw, [switch]$Wylacz)

$Folder  = Split-Path -Parent $MyInvocation.MyCommand.Path
$Zadanie = 'Aktualizacja strony volleykobylka co godzine'
$Log     = Join-Path $Folder 'aktualizacja-z-komputera.log'
$Repo    = 'Mateusz-84/strona-easy-wrap-volley'
$Gh      = Join-Path $env:ProgramFiles 'GitHub CLI\gh.exe'

function Zapisz($tekst) {
    "$(Get-Date -Format 'yyyy-MM-dd HH:mm')  $tekst" | Add-Content -Path $Log -Encoding UTF8
    # log nie rośnie w nieskończoność: zostaje 300 ostatnich linii
    $linie = @(Get-Content $Log -Encoding UTF8)
    if ($linie.Count -gt 400) { $linie | Select-Object -Last 300 | Set-Content $Log -Encoding UTF8 }
}

if ($Wylacz) {
    schtasks /Delete /TN $Zadanie /F | Out-Host
    exit
}

if ($Ustaw) {
    $vbs = Join-Path $Folder 'aktualizacja-z-komputera-ukryta.vbs'
    $uzytkownik = "$env:USERDOMAIN\$env:USERNAME"
    # Co godzinę od 8:07 do 23:07 (start o 7 po pełnej, żeby nie trafiać w tłok na GitHubie).
    # Gdy komputer był wyłączony – nadrabia raz po włączeniu.
    $xml = @"
<?xml version="1.0" encoding="UTF-16"?>
<Task version="1.4" xmlns="http://schemas.microsoft.com/windows/2004/02/mit/task">
  <RegistrationInfo><Description>Prosi GitHuba o aktualizacje strony volleykobylka.pl (wyniki, tabela, posty). Skrypt: $Folder\aktualizacja-z-komputera.ps1</Description></RegistrationInfo>
  <Triggers>
    <CalendarTrigger>
      <StartBoundary>2026-01-01T08:07:00</StartBoundary>
      <Repetition><Interval>PT1H</Interval><Duration>PT15H</Duration><StopAtDurationEnd>false</StopAtDurationEnd></Repetition>
      <ScheduleByDay><DaysInterval>1</DaysInterval></ScheduleByDay>
      <Enabled>true</Enabled>
    </CalendarTrigger>
  </Triggers>
  <Principals><Principal id="Author"><UserId>$uzytkownik</UserId><LogonType>InteractiveToken</LogonType><RunLevel>LeastPrivilege</RunLevel></Principal></Principals>
  <Settings>
    <MultipleInstancesPolicy>IgnoreNew</MultipleInstancesPolicy>
    <DisallowStartIfOnBatteries>false</DisallowStartIfOnBatteries>
    <StopIfGoingOnBatteries>false</StopIfGoingOnBatteries>
    <StartWhenAvailable>true</StartWhenAvailable>
    <RunOnlyIfNetworkAvailable>true</RunOnlyIfNetworkAvailable>
    <ExecutionTimeLimit>PT5M</ExecutionTimeLimit>
    <Enabled>true</Enabled>
  </Settings>
  <Actions Context="Author">
    <Exec><Command>wscript.exe</Command><Arguments>"$vbs"</Arguments></Exec>
  </Actions>
</Task>
"@
    $tmp = Join-Path $env:TEMP 'aktualizacja-volleykobylka.xml'
    $xml | Set-Content -Path $tmp -Encoding Unicode
    schtasks /Create /TN $Zadanie /XML $tmp /F | Out-Host
    Remove-Item $tmp -ErrorAction SilentlyContinue
    Write-Host 'Zadanie ustawione. Pierwsze sprawdzenie teraz...'
}

# --- prośba o aktualizację ---------------------------------------------
if (-not (Test-Path $Gh)) { Zapisz 'BŁĄD: brak programu gh (GitHub CLI) – zainstaluj: winget install GitHub.cli'; exit 1 }

# Nie dubluj: jeśli aktualizacja właśnie trwa albo czeka w kolejce, nic nie rób
$trwa = & $Gh run list -R $Repo --workflow aktualizacja.yml --limit 5 --json status --jq '[.[] | select(.status != \"completed\")] | length' 2>&1
if ($LASTEXITCODE -ne 0) { Zapisz "BŁĄD: GitHub nie odpowiada lub gh nie jest zalogowany ($trwa). Zaloguj: gh auth login"; exit 1 }
if ([int]$trwa -gt 0) { Zapisz 'Aktualizacja już trwa – pomijam.'; exit 0 }

$wynik = & $Gh workflow run aktualizacja.yml -R $Repo --ref main 2>&1
if ($LASTEXITCODE -eq 0) { Zapisz 'Poproszono GitHuba o aktualizację strony.' }
else { Zapisz "BŁĄD: nie udało się uruchomić aktualizacji ($wynik)"; exit 1 }
