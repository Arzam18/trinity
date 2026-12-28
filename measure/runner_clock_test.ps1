# The runner's rules about time, tried with a stand-in clock (Session, 28
# December 2026; the same kind of check as on 21 and 23 December, now kept).
# Takes the functions out of runner/runner.ps1 as they are, replaces only the
# clock, the idle time, Trinity Away and the jobs' lengths, and asks what
# would start and when the PC would wake. Changes nothing on the machine:
#   pwsh -NoProfile -File measure/runner_clock_test.ps1
$file = Join-Path (Join-Path (Join-Path $PSScriptRoot "..") "runner") "runner.ps1"
$errors = $null
$ast = [Management.Automation.Language.Parser]::ParseFile((Resolve-Path $file), [ref]$null, [ref]$errors)
if ($errors.Count) { throw "runner.ps1 does not parse" }
foreach ($p in $ast.ParamBlock.Parameters) { if ($p.DefaultValue -and $p.Name.VariablePath.UserPath -match "Evening|Morning|Night|LongJob") { Set-Variable $p.Name.VariablePath.UserPath (Invoke-Expression $p.DefaultValue.Extent.Text) } }
foreach ($f in $ast.FindAll({ param($n) $n -is [Management.Automation.Language.FunctionDefinitionAst] }, $false)) {
    if ($f.Name -match "^(Test-|Get-)" -and $f.Name -notmatch "Get-(IdleMinutes|AwayBackBy|ExpectedMinutes|Fingerprint|Approval|Queue|JobStatus|StayAwake)|Test-(Away|RestartPending|Busy|Cargo|PcFree)$") { . ([scriptblock]::Create($f.Extent.Text)) }
}
$script:Now = Get-Date
function Get-Date { return $script:Now }
function Get-IdleMinutes { return $script:Idle }
function Test-Away { return $script:Away }
function Get-AwayBackBy { return $script:Back }
function Get-ExpectedMinutes($Job, $LimitHours) { return $Job.Long }
function Get-StayAwakeReason { return $script:Video }
function Test-RestartPending { return $false }
function Test-Busy { return $false }
function Write-Note($t) { }
$RunnerDir = [IO.Path]::GetTempPath()
$limits = @{ "x.ps1" = 9.0 }
function J([string]$Id, [int]$Long, [string[]]$A = @()) { [pscustomobject]@{ Id = $Id; Script = "x.ps1"; Args = $A; Long = $Long; PartnerId = "" } }
$pair = @((J "pair-a" 300), (J "pair-b" 309)); $short = @(J "short" 12); $train = @([pscustomobject]@{ Id = "train"; Script = "tools/net/kb16.ps1"; Args = @("-Resume"); Long = 600; PartnerId = "" })
$bad = 0; $n = 0
function At([string]$Clock, $IdleNow = 40, $AwayNow = $false, $BackAt = $null, [string]$Playing = "") {
    $script:Now = [DateTime]::ParseExact("2026-12-28 $Clock", "yyyy-MM-dd HH:mm", $null); $script:Idle = $IdleNow; $script:Away = $AwayNow; $script:Video = $Playing
    $script:Back = if ($BackAt) { [DateTime]::ParseExact("2026-12-28 $BackAt", "yyyy-MM-dd HH:mm", $null) } else { $null }
    $script:EveningHold = $null; $script:WokeAt = $null; $script:StartedAt = $script:Now.AddDays(-1)
}
function Check([string]$What, $Got, $Want) {
    $script:n++
    $g = if ($Got -is [DateTime]) { $Got.ToString("ddd HH:mm", [Globalization.CultureInfo]::InvariantCulture) } else { "$Got" }
    if ($g -ne "$Want") { $script:bad++; Write-Host "WRONG: $What : $g, wanted $Want" } else { Write-Host "ok: $What : $g" }
}
# 1. Long jobs from 7 pm.
At "18:59"; Check "a long job at 6:59 pm" (Test-JobFits $pair[0] 9) False
At "19:00"; Check "a long job at 7 pm" (Test-JobFits $pair[0] 9) True
At "01:40"; Check "the second half at 1:40 am" (Test-JobFits $pair[1] 9) True
At "02:00"; Check "the second half at 2 am (would end after 6:55)" (Test-JobFits $pair[1] 9) False
At "12:00"; Check "a long job at noon" (Test-JobFits $pair[0] 9) False
At "12:00"; Check "a short job at noon" (Test-JobFits $short[0] 9) True
At "12:00" 10 $true; Check "a long job at noon, Trinity Away" (Test-JobFits $pair[0] 9) True
At "12:00" 10 $true "16:00"; Check "a long job at noon, back by 4 pm" (Test-JobFits $pair[0] 9) False
# 2. A resumable job by day ends by 7 pm while a pair waits.
At "13:00"; $script:EveningHold = Get-EveningHold ($train + $pair) $limits; Check "training at 1 pm with a pair waiting must end by" (Get-ResumableDeadline) "Mon 19:00"
At "13:00"; $script:EveningHold = Get-EveningHold $train $limits; Check "training at 1 pm, nothing else waiting" (Get-ResumableDeadline) "Tue 06:55"
At "18:00"; $script:EveningHold = Get-EveningHold ($train + $pair) $limits; Check "training at 6 pm with a pair waiting starts" (Test-JobFits $train[0] 9) False
At "20:00"; $script:EveningHold = Get-EveningHold ($train + $pair) $limits; Check "no hold any more at 8 pm" ($null -eq $script:EveningHold) True
# (Referee, 28 December: a resumable job still running at 6:59 pm with a pair
# waiting.) It gets its minutes when it starts, so it has ended by then; and
# the runner starts nothing while a job runs, so the two never play together.
At "13:00"; $script:EveningHold = Get-EveningHold ($train + $pair) $limits; $m = [int]@(Get-FittedArgs $train[0] 9)[-1]
Check "training started at 1 pm, a pair waiting: minutes given" $m 335
Check "it ends, 25 minutes for its own ending included, at" $script:Now.AddMinutes($m + 25) "Mon 19:00"
At "18:59"; $script:EveningHold = Get-EveningHold ($train + $pair) $limits; Check "training at 6:59 pm, a pair waiting: starts" (Test-JobFits $train[0] 9) False
At "19:00"; Check "the pair at 7 pm on an idle PC: starts" (Test-JobFits $pair[0] 9) True
Check "it is chosen before the training" (@(Get-ChoosingOrder ($train + $pair))[0].Id) "pair-a"
# 3. The alarm, set on every check.
At "10:00" 0; Check "in use at 10 am, a pair waits" (Get-NextAlarm $pair $limits) "Mon 19:00"
At "10:00" 0; Check "in use at 10 am, a short job waits (no waking behind him by day)" (Get-NextAlarm $short $limits) "Mon 19:00"
At "10:00" 200; Check "unused since long, a pair waits" (Get-NextAlarm $pair $limits) "Mon 19:00"
At "18:50" 0; Check "in use at 6:50 pm" (Get-NextAlarm $pair $limits) "Mon 19:26"
At "18:50" 20; Check "last used 6:30 pm, looked at 6:50 pm" (Get-NextAlarm $pair $limits) "Mon 19:06"
At "18:20" 0; Check "in use at 6:20 pm" (Get-NextAlarm $pair $limits) "Mon 19:00"
At "19:30" 0; Check "in use at 7:30 pm" (Get-NextAlarm $pair $limits) "Mon 20:06"
At "23:50" 5; Check "used at 11:45 pm" (Get-NextAlarm $pair $limits) "Tue 00:21"
At "02:00" 0; Check "in use at 2 am: no half fits any more" (Get-NextAlarm $pair $limits) "Mon 19:00"
At "06:58" 0; Check "7 am, a short job waits" (Get-NextAlarm $short $limits) "Mon 07:34"
At "06:50" 0; Check "6:50 am, a pair waits" (Get-NextAlarm $pair $limits) "Mon 19:00"
At "10:00" $null; Check "nobody signed in, 10 am" (Get-NextAlarm $pair $limits) "Mon 19:00"
At "20:00" 50 $true "22:00"; Check "8 pm, back by 10 pm, unused: no alarm a minute ahead" (Get-NextAlarm $pair $limits) "Tue 19:00"
# 4. Sleep: the night's rules only from 9 pm.
$script:NothingFits = $true; $script:NextStart = $null
At "20:00" 45 $false $null "a film"; Check "8 pm, a film is playing: sleep?" (Test-SleepNow) False
At "20:00" 45; Check "8 pm, unused, nothing playing: sleep?" (Test-SleepNow) True
At "20:00" $null; Check "8 pm, idle time unknown: sleep?" (Test-SleepNow) False
At "21:30" 45 $false $null "a film"; Check "9:30 pm as before (a film does not count)" (Test-SleepNow) True
At "03:00" $null; Check "3 am, nobody signed in: sleep?" (Test-SleepNow) True
Write-Host "$n situations, $bad wrong"
if ($bad) { exit 1 }
