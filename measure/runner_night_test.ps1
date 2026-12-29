# Whole nights and days of the runner's own main loop with a stand-in clock
# (Session, 28 December 2026). The loop, the choosing, the rest, the alarm and
# the sleep are runner/runner.ps1's own text; pretended are the clock, the
# waiting, the PC's sleep (it lasts until the alarm that was set), the queue
# and the jobs (they take their minutes and then do what Invoke-Job does at
# its end). Prints a timeline and checks it. Changes nothing on the machine:
#   pwsh -NoProfile -File measure/runner_night_test.ps1
$file = Resolve-Path (Join-Path (Join-Path (Join-Path $PSScriptRoot "..") "runner") "runner.ps1")
$ast = [Management.Automation.Language.Parser]::ParseFile($file, [ref]$null, [ref]$null)
foreach ($p in $ast.ParamBlock.Parameters) { if ($p.DefaultValue -and $p.Name.VariablePath.UserPath -match "Evening|Morning|Night|LongJob|RestMin|PollSec|MinFree") { Set-Variable $p.Name.VariablePath.UserPath (Invoke-Expression $p.DefaultValue.Extent.Text) } }
$fake = "Initialize-Clone|Initialize-Account|Initialize-Sleeper|Invoke-Git|Get-IdleMinutes|Get-Queue|Get-JobStatus|Test-JobPending|Get-Approval|Select-ApprovedCommit|Get-ExpectedMinutes|Get-FreeGB|Test-RestartPending|Test-Busy|Invoke-Job|Publish-Log|Write-Log|Write-Note|Set-Awake|Get-StayAwakeReason|Test-Cargo|Get-AwayBackBy|Test-Away"
foreach ($f in $ast.FindAll({ param($n) $n -is [Management.Automation.Language.FunctionDefinitionAst] }, $false)) { if ($f.Name -notmatch "^($fake)$") { . ([scriptblock]::Create($f.Extent.Text)) } }
$loop = @($ast.FindAll({ param($n) $n -is [Management.Automation.Language.WhileStatementAst] }, $false) | Where-Object { $_.Extent.Text -match "Invoke-Cycle" })[-1].Extent.Text
if (-not ("TrinityRunner.Sleeper" -as [type])) {
    Add-Type -TypeDefinition 'using System; namespace TrinityRunner { public static class Sleeper { public static long At = 0; public static bool Slept = false; public static string WakeAt(long t) { At = t; return ""; } public static void NoAlarm() { At = 0; } public static string Sleep() { Slept = true; return ""; } } }'
}
$env:OS = "Windows_NT"
$RunnerDir = Join-Path ([IO.Path]::GetTempPath()) "no-such-runner"; $Machine = "pc"; $Clone = $RunnerDir; $Once = $false
$IdPattern = ".*"; $ArgPattern = ".*"; $Ready = @("x.ps1", "tools/net/kb16.ps1"); $LogFile = ""
function T([string]$s) { [DateTime]::ParseExact($s, "yyyy-MM-dd HH:mm", $null) }
function Say([string]$What) { $script:lines += "$($script:Now.ToString('ddd HH:mm', [Globalization.CultureInfo]::InvariantCulture)) $What" }
function Get-Date {
    if ([TrinityRunner.Sleeper]::Slept) {
        [TrinityRunner.Sleeper]::Slept = $false
        $w = if ([TrinityRunner.Sleeper]::At -gt 0) { [DateTime]::FromFileTimeUtc([TrinityRunner.Sleeper]::At).ToLocalTime() } else { $script:End }
        # Ayman or the installed 11 pm / 6 am timers may come first.
        foreach ($o in $script:OtherWakes) { if ($o -gt $script:Now -and $o -lt $w) { $w = $o } }
        if ($w -gt $script:Now) { $script:Now = $w }
        $script:SilentUntil = $script:Now.AddSeconds(20)      # the beacon writes again a little after a wake
        Say "awake"
    }
    if ($script:Now -ge $script:End) { throw "END" }
    return $script:Now
}
function Start-Sleep([int]$Seconds, [int]$Milliseconds) { $script:Now = $script:Now.AddSeconds($Seconds) }
function Get-IdleMinutes { if ($script:SilentUntil -and $script:Now -lt $script:SilentUntil) { return $null }; $u = $script:Used | Where-Object { $_ -le $script:Now } | Select-Object -Last 1; return ($script:Now - $u).TotalMinutes }
function Test-Away { $i = Get-IdleMinutes; if ($null -eq $i -or $null -eq $script:Click) { return $false }; if ($null -ne $script:Back -and $script:Now -ge $script:Back) { return $false }; return ($script:Now.AddMinutes(-$i) -le $script:Click.AddMinutes(10) -and $script:Now -ge $script:Click) }
function Get-AwayBackBy { return $script:Back }
function Get-StayAwakeReason { return $script:Video }
function Get-Queue { return $script:Queue }
function Get-JobStatus { return $script:Done }
function Test-JobPending($Status, [string]$Id) { return -not $Status.ContainsKey($Id) }
function Get-Approval { return [pscustomobject]@{ Commit = "abc"; Fingerprint = "f"; Limits = @{ "x.ps1" = 9.0; "tools/net/kb16.ps1" = 9.0 } } }
function Select-ApprovedCommit($a) { return $true }
function Get-ExpectedMinutes($Job, [double]$LimitHours) { return [Math]::Round($Job.Real * 1.1 + 5) }
function Get-FreeGB { return 200 }
function Test-RestartPending { return $false }
function Test-Busy { return $false }
function Initialize-Clone { }
function Initialize-Sleeper { }
function Invoke-Git { return @() }
function Set-Awake { }
function Write-Note { }
function Write-Log([string]$t) { if ($t -match "failed|Not sleeping" -and $t -notmatch "END$") { Say $t } }
function Publish-Log([string]$t) { if ($t -match "^SLEEP") { Say $t } }
function Test-Path { return $true -and ($args -join " ") -notmatch "STOP" }
# The end of the real Invoke-Job, word for word: the line that orders the rest.
$restLine = ($ast.FindAll({ param($n) $n -is [Management.Automation.Language.IfStatementAst] -and $n.Extent.Text -match '^if \(\$minutes -gt \$LongJobMinutes' }, $true) | Select-Object -First 1).Extent.Text
if (-not $restLine) { throw "the rest line was not found in Invoke-Job" }
function Invoke-Job($Job, $Hours, [string]$Commit) {
    $j = $script:Queue | Where-Object { $_.Id -eq $Job.Id }
    Say "start $($Job.Id)"
    $minutes = $j.Real; $reason = ""
    if (Test-ResumableTraining $Job) { $minutes = [Math]::Min($minutes, [int]@($Job.Args)[-1]) }
    $script:Now = $script:Now.AddMinutes($minutes)
    $script:Done[$Job.Id] = "DONE"; $script:JobSinceSleep = $true
    Invoke-Expression $restLine
    Say "end $($Job.Id)"
}
function J([string]$Id, [int]$Real, [string]$Partner = "", [string]$Script = "x.ps1", [string[]]$A = @()) { [pscustomobject]@{ Id = $Id; Machine = "pc"; Script = $Script; Args = $A; Real = $Real; PartnerId = $Partner } }
$bad = 0
function Night([string]$Title, [string]$From, [string]$To, $Jobs, [string[]]$Want, $UsedAt, $ClickAt = $null, $BackAt = $null, [string]$Playing = "", [string[]]$Wakes = @()) {
    $script:Now = T $From; $script:End = T $To; $script:Queue = @($Jobs); $script:Used = @($UsedAt | ForEach-Object { T $_ }); $script:Click = if ($ClickAt) { T $ClickAt } else { $null }; $script:Back = if ($BackAt) { T $BackAt } else { $null }
    $script:Video = $Playing; $script:OtherWakes = @($Wakes | ForEach-Object { T $_ }); $script:Done = @{}; $script:lines = @(); $script:SilentUntil = $null
    $script:JobSinceSleep = $false; $script:NothingFits = $false; $script:NextStart = $null; $script:EveningHold = $null; $script:WokeAt = $null; $script:RestUntil = $null; $script:RestFor = ""; $script:StartedAt = $script:Now.AddDays(-1); $script:AlarmAt = $null; $script:AlarmLogged = $null; $script:LastNote = ""
    [TrinityRunner.Sleeper]::At = 0; [TrinityRunner.Sleeper]::Slept = $false
    try { Invoke-Expression $loop } catch { if ("$($_.Exception.Message)" -notmatch "END") { Say "ERROR $($_.Exception.Message) $($_.InvocationInfo.PositionMessage)" } }
    $starts = @($script:lines | Where-Object { $_ -match "\d start \S+$| ERROR " })
    $ok = (($starts -join "; ") -eq ($Want -join "; "))
    if (-not $ok) { $script:bad++ }
    Write-Host "$(if ($ok) { 'ok' } else { 'WRONG' }): $Title"
    if (-not $ok) { Write-Host "   wanted: $($Want -join '; ')" }
    $script:lines | ForEach-Object { Write-Host "     $_" }
}
$a = J "pair-a" 256 "pair-b"; $b = J "pair-b" 276; $tr = J "training" 480 "" "tools/net/kb16.ps1" @("-Resume")
Night "an evening pair, Trinity Away at 6:30 pm" "2026-12-29 18:00" "2026-12-30 07:20" @($a, $b) @("Tue 18:40 start pair-a", "Tue 23:26 start pair-b") @("2026-12-29 18:31") "2026-12-29 18:30"
Night "he presses Sleep himself at 6:20 pm, no Trinity Away" "2026-12-29 18:10" "2026-12-30 07:20" @($a, $b) @("Tue 19:00 start pair-a", "Tue 23:47 start pair-b") @("2026-12-29 18:20")
Night "a pair by day under Trinity Away" "2026-12-29 09:50" "2026-12-29 23:50" @($a, $b) @("Tue 10:00 start pair-a", "Tue 14:46 start pair-b") @("2026-12-29 09:55") "2026-12-29 09:55"
Night "the same beside a download: a rest awake" "2026-12-29 09:50" "2026-12-29 23:50" @($a, $b) @("Tue 10:00 start pair-a", "Tue 14:46 start pair-b") @("2026-12-29 09:55") "2026-12-29 09:55" $null "a download"
Night "the 11 pm alarm comes in the middle of a rest" "2026-12-29 18:00" "2026-12-30 07:20" @($a, $b) @("Tue 18:40 start pair-a", "Tue 23:26 start pair-b") @("2026-12-29 18:31") "2026-12-29 18:30" $null "" @("2026-12-29 23:00")
Night "too late for both halves: neither is played" "2026-12-29 21:30" "2026-12-30 07:20" @($a, $b) @() @("2026-12-29 21:45")
Night "training by day, then the pair at 7 pm" "2026-12-29 08:00" "2026-12-30 07:20" @($a, $b, $tr) @("Tue 08:30 start training", "Tue 19:00 start pair-a", "Tue 23:47 start pair-b") @("2026-12-29 08:00")
Write-Host "$bad wrong"
if ($bad) { exit 1 }
