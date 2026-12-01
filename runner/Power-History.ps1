# Trinity Power-History (1 December 2026): when and how this PC went to
# sleep, was shut down or stopped without warning in the last four days,
# read from Windows' own System log, and when each of the runner's last
# jobs last wrote to its output file. It only reads and shows; it changes
# nothing. Made after two long jobs were cut off overnight (29-30 November
# and 30 November-1 December) with the PC found off in the morning: one
# screenshot of this window tells "switched off" from "crashed".
# No user or computer names are shown.
param([string]$RunnerDir = "C:\TrinityRunner", [int]$Days = 4)

# One plain line for a System-log event, or $null to leave it out.
function Get-PowerLine($e) {
    $text = "$($e.Message)" -replace '\s+', ' '
    switch ("$($e.ProviderName)|$($e.Id)") {
        "Microsoft-Windows-Kernel-Power|41" { return "UNEXPECTED STOP: Windows found at this start that it had not been shut down (crash, freeze, power cut or power button held)" }
        "EventLog|6008" {
            $when = if ($text -match 'shutdown at (.+?) was unexpected') { $Matches[1] -replace '[^\x20-\x7E]', '' } else { "?" }
            return "UNEXPECTED STOP: Windows says the PC went down without warning at $when"
        }
        "Microsoft-Windows-Kernel-Power|86" { return "HEAT: Windows shut the PC down because it was too hot" }
        "Microsoft-Windows-WER-SystemErrorReporting|1001" { return "CRASH: Windows restarted after a blue-screen error" }
        "User32|1074" {
            $p = @($e.Properties | ForEach-Object { "$($_.Value)" })
            $who = if ($p.Count -gt 0) { ($p[0] -split '[\\/]')[-1] -replace '\s*\(.*$', '' } else { "?" }
            $kind = if ($p.Count -gt 4) { $p[4] } else { "shutdown" }
            return "ASKED FOR: $kind, asked for by $who"
        }
        "Microsoft-Windows-Kernel-Power|109" {
            $why = if ($text -match 'Shutdown Reason:\s*(.+?)\s*$') { $Matches[1] } else { "" }
            return "shutdown begun" + $(if ($why) { " (reason: $why)" } else { "" })
        }
        "EventLog|6006" { return "clean shutdown finished" }
        "Microsoft-Windows-Kernel-General|13" { return "clean shutdown finished" }
        "EventLog|6005" { return "Windows started" }
        "Microsoft-Windows-Kernel-General|12" { return "Windows started" }
        "Microsoft-Windows-Kernel-Power|42" {
            $why = if ($text -match 'Sleep Reason:\s*(.+?)\s*$') { $Matches[1] } else { "" }
            return "went to sleep" + $(if ($why) { " (reason: $why)" } else { "" })
        }
    }
    return $null
}

function Show-PowerHistory($Events, [int]$Most = 24) {
    $lines = @(); $seen = @{}
    foreach ($e in ($Events | Sort-Object TimeCreated)) {
        $line = Get-PowerLine $e
        if (-not $line) { continue }
        # Windows writes a start and a shutdown under two names: show each once.
        if ($seen.ContainsKey($line) -and ($e.TimeCreated - $seen[$line]).TotalMinutes -lt 3) { continue }
        $seen[$line] = $e.TimeCreated
        $lines += ("{0}  {1}" -f $e.TimeCreated.ToString("ddd dd MMM HH:mm", [Globalization.CultureInfo]::InvariantCulture), $line)
    }
    if ($lines.Count -eq 0) { Write-Host "  (no sleep, shutdown or start found in Windows' System log)"; return }
    if ($lines.Count -gt $Most) { Write-Host "  ... ($($lines.Count - $Most) older lines left out)"; $lines = $lines[($lines.Count - $Most)..($lines.Count - 1)] }
    foreach ($l in $lines) { Write-Host "  $l" }
}

if ($MyInvocation.InvocationName -ne '.') {
    Write-Host "Trinity Power-History, $(Get-Date -Format 'ddd dd MMM yyyy HH:mm'): the last $Days days, oldest first"
    try {
        $events = @(Get-WinEvent -FilterHashtable @{ LogName = "System"; Id = 12, 13, 41, 42, 86, 109, 1001, 1074, 6005, 6006, 6008; StartTime = (Get-Date).AddDays(-$Days) } -ErrorAction SilentlyContinue)
        Show-PowerHistory $events
    } catch { Write-Host "  Could not read Windows' System log: $($_.Exception.Message)" }
    Write-Host ""
    Write-Host "Last time each recent job wrote to its output file (a running game writes every minute or two):"
    try {
        $files = @(Get-ChildItem -LiteralPath (Join-Path $RunnerDir "state") -Filter "job-*.out.txt" -ErrorAction Stop | Sort-Object LastWriteTime -Descending | Select-Object -First 5)
        if ($files.Count -eq 0) { Write-Host "  (no job output files found)" }
        foreach ($f in $files) { Write-Host ("  {0}  {1}" -f $f.LastWriteTime.ToString("ddd dd MMM HH:mm", [Globalization.CultureInfo]::InvariantCulture), ($f.Name -replace '^job-|\.out\.txt$', '')) }
    } catch { Write-Host "  Could not read the runner's job files: $($_.Exception.Message)" }
    Write-Host ""
    Write-Host "Send Claude a screenshot of this whole window."
}
