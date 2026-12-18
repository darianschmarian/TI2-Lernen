# Schreibt eine Übersicht des Transkriptionsstands nach Transkripte\_zusammenfassung.txt
$base = $PSScriptRoot
$out  = Join-Path $base 'Transkripte'
$f    = Join-Path $out '_zusammenfassung.txt'
$quellen = @(
    @{ N = 'Kurzvideos';        Dir = Join-Path $base 'Videos';                                 Out = $out },
    @{ N = 'Live WiSe 25/26';   Dir = Join-Path $base 'WiSe2526VorlesungLive';                  Out = Join-Path $out 'Live-WiSe2526' },
    @{ N = 'Live WiSe 26/27';   Dir = Join-Path (Split-Path $base) 'WiSe2627\WiSe2627VorlesungLive'; Out = Join-Path $out 'Live-WiSe2627' }
)
$z = @("Stand der Transkription: $(Get-Date -f 'dd.MM.yyyy HH:mm')", "")
foreach ($q in $quellen) {
    $v = @(Get-ChildItem $q.Dir -Recurse -File -Include *.mp4,*.mkv,*.webm,*.m4a,*.mp3 -EA SilentlyContinue)
    $fehlt = @($v | Where-Object { -not (Test-Path (Join-Path $q.Out ($_.BaseName + '.txt'))) })
    $z += "$($q.N): $($v.Count - $fehlt.Count) von $($v.Count) fertig"
    $fehlt | ForEach-Object { $z += "   fehlt: $($_.Name)" }
}
$log = Join-Path $out '_log.txt'
$z += "", "CPU-Fallbacks / Fehler laut Log:"
$z += @(Select-String -Path $log -Pattern 'CPU|FEHLER' -EA SilentlyContinue | ForEach-Object { '   ' + $_.Line })
$z += "", "Fehlendes nachholen: powershell -ExecutionPolicy Bypass -File `"$base\transkribiere-gpu.ps1`""
$z | Set-Content $f -Encoding UTF8
