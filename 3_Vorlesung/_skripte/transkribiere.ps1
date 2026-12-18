# Transkribiert TI2-Videos mit Whisper. Wiederverwendbar:
#   powershell -ExecutionPolicy Bypass -File transkribiere.ps1                 (Standard-Stapel)
#   powershell -ExecutionPolicy Bypass -File transkribiere.ps1 -Stapel 01,02   (andere Stapel)
#   powershell -ExecutionPolicy Bypass -File transkribiere.ps1 -Stapel alle
# Vorhandene Transkripte werden übersprungen; wartet, solange schon ein anderer Whisper-Prozess läuft.
param([string[]]$Stapel = @('03','06','07','08','09','14','16','17','18','20'), [string]$Modell = 'small')

$base   = $PSScriptRoot
$out    = Join-Path $base 'Transkripte'
$alt    = Join-Path $base 'Videos\Transkripte'
New-Item -ItemType Directory -Force $out | Out-Null
$log    = Join-Path $out '_log.txt'

$videos = Get-ChildItem (Join-Path $base 'Videos') -Recurse -Filter *.mp4 | Sort-Object Name
if ($Stapel -notcontains 'alle') {
    $rx = '^ti2-(' + (($Stapel | ForEach-Object { '{0:D2}' -f [int]$_ }) -join '|') + ')-'
    $videos = $videos | Where-Object Name -match $rx
}

foreach ($v in $videos) {
    $txt = $v.BaseName + '.txt'
    # warten, solange ein anderer Whisper läuft (z. B. manuell gestartet)
    while (Get-CimInstance Win32_Process -Filter "Name like 'python%'" | Where-Object { $_.CommandLine -match '-m whisper' }) {
        Start-Sleep 30
    }
    if ((Test-Path (Join-Path $out $txt)) -or (Test-Path (Join-Path $alt $txt))) { continue }
    "$(Get-Date -f 'HH:mm') start $($v.Name)" | Add-Content $log
    python -m whisper $v.FullName --model $Modell --language de --output_format txt --output_dir $out
    "$(Get-Date -f 'HH:mm') fertig $($v.Name) (Exit $LASTEXITCODE)" | Add-Content $log
}
"$(Get-Date -f 'HH:mm') alles erledigt" | Add-Content $log
