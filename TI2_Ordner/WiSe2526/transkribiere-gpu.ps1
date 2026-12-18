# Transkribiert TI2-Videos auf der Grafikkarte (Const-me/Whisper, C:\Users\darian\Tools\whisper-gpu).
#   powershell -ExecutionPolicy Bypass -File transkribiere-gpu.ps1
# Quellen (jede bekommt ihren eigenen Ausgabeordner, damit gleiche Themen aus
# verschiedenen Semestern sich nicht überschreiben):
#   WiSe2526\Videos                    -> Transkripte\            (Kurzvideos, Prüfungs-Stapel zuerst)
#   WiSe2526\WiSe2526VorlesungLive     -> Transkripte\Live-WiSe2526\
#   WiSe2627\WiSe2627VorlesungLive     -> Transkripte\Live-WiSe2627\
# Vorhandene Transkripte werden übersprungen. Beendet beim Start alte Transkriptions-Jobs.
param([string[]]$Zuerst = @('03','06','07','08','09','14','16','17','18','20'))

$base = $PSScriptRoot
$tool = 'C:\Users\darian\Tools\whisper-gpu'
$out  = Join-Path $base 'Transkripte'
$log  = Join-Path $out '_log.txt'
New-Item -ItemType Directory -Force $out | Out-Null

Get-CimInstance Win32_Process | Where-Object { $_.ProcessId -ne $PID -and ($_.CommandLine -match 'transkribiere(-gpu)?\.ps1' -or $_.CommandLine -match '-m whisper' -or $_.ExecutablePath -like "$tool\*") } |
    ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }

$quellen = @(
    @{ Dir = Join-Path $base 'Videos';                                Out = $out },
    @{ Dir = Join-Path $base 'WiSe2526VorlesungLive';                 Out = Join-Path $out 'Live-WiSe2526' },
    @{ Dir = Join-Path (Split-Path $base) 'WiSe2627\WiSe2627VorlesungLive'; Out = Join-Path $out 'Live-WiSe2627' }
)
$rx = '^ti2-(' + ($Zuerst -join '|') + ')-'
$jobs = foreach ($q in $quellen) {
    if (-not (Test-Path $q.Dir)) { continue }
    Get-ChildItem $q.Dir -Recurse -File -Include *.mp4,*.mkv,*.webm,*.m4a,*.mp3 |
        ForEach-Object { [pscustomobject]@{ V = $_; Out = $q.Out; Prio = $(if ($_.Name -match $rx) { 0 } else { 1 }) } }
}
$jobs = $jobs | Sort-Object Prio, @{ e = { $_.V.FullName } }

foreach ($j in $jobs) {
    $v = $j.V; $o = $j.Out
    New-Item -ItemType Directory -Force $o | Out-Null
    $txt = $v.BaseName + '.txt'
    $ziel = Join-Path $o $txt
    $neben = Join-Path $v.DirectoryName $txt
    if (Test-Path $neben) { Move-Item $neben $ziel -Force }
    if ((Test-Path $ziel) -or (($o -eq $out) -and (Test-Path (Join-Path $base "Videos\Transkripte\$txt")))) { continue }
    "$(Get-Date -f 'HH:mm') GPU start $($v.Name)" | Add-Content $log
    # GPU mit Zeitlimit (30 min, Live-Vorlesungen sind lang); hängt es, Fallback auf CPU-Whisper
    $p = Start-Process "$tool\cli\main.exe" -ArgumentList "-m `"$tool\ggml-small.bin`" -l de -otxt -f `"$($v.FullName)`"" -WindowStyle Hidden -PassThru
    $limit = if ($o -eq $out) { 300000 } else { 1800000 }   # Kurzvideos 5 min, Live 30 min
    if (-not $p.WaitForExit($limit)) { Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue }
    if (Test-Path $neben) { Move-Item $neben $ziel -Force; $s = 'fertig' }
    else {
        "$(Get-Date -f 'HH:mm') GPU haengt, CPU-Fallback $($v.Name)" | Add-Content $log
        python -m whisper $v.FullName --model small --language de --output_format txt --output_dir $o *> $null
        $s = if (Test-Path $ziel) { 'fertig (CPU)' } else { 'FEHLER' }
    }
    "$(Get-Date -f 'HH:mm') GPU $s $($v.Name)" | Add-Content $log
}
"$(Get-Date -f 'HH:mm') GPU alles erledigt" | Add-Content $log
