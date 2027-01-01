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
foreach ($p in $ast.ParamBlock.Parameters) { if ($p.DefaultValue -and $p.Name.VariablePath.UserPath -match "Evening|Morning|Night|LongJob|RestMinutes") { Set-Variable $p.Name.VariablePath.UserPath (Invoke-Expression $p.DefaultValue.Extent.Text) } }
foreach ($f in $ast.FindAll({ param($n) $n -is [Management.Automation.Language.FunctionDefinitionAst] }, $false)) {
    if ($f.Name -match "^(Test-|Get-|Set-Woke$)" -and $f.Name -notmatch "Get-(IdleMinutes|AwayBackBy|ExpectedMinutes|Fingerprint|Approval|Queue|JobStatus|StayAwake)|Test-(Away|RestartPending|Busy|Cargo|PcFree)$") { . ([scriptblock]::Create($f.Extent.Text)) }
}
$script:Now = Get-Date
$script:RestUntil = $null; $script:RestFor = ""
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
    $script:RestUntil = $null; $script:RestFor = ""
    $script:EveningHold = $null; $script:WokeAt = $null; $script:WokeByHand = $false; $script:StartedAt = $script:Now.AddDays(-1)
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
# 5. The rest after a long job (Ayman, 28 December 2026).
function Rest([string]$Clock) { $script:RestUntil = [DateTime]::ParseExact("2026-12-28 $Clock", "yyyy-MM-dd HH:mm", $null) }
$script:NothingFits = $false; $script:NextStart = $null
At "23:35"; Check "no long job before: rest left" (Get-RestLeft) 0
At "23:35"; Rest "23:58"; Check "first half ended 11:28 pm, looked at 11:35: minutes of rest left" (Get-RestLeft) 23
At "01:30"; Rest "01:45"; Check "second half (309) with 15 minutes of rest left: 6:54, fits" (Test-JobFits $pair[1] 9) True
At "01:30"; Rest "01:50"; Check "with 20 minutes of rest left: 6:59, does not fit" (Test-JobFits $pair[1] 9) False
At "23:35"; Rest "23:58"; $script:RestFor = "pair-b"; $script:NextStart = $script:RestUntil; Check "rest at 11:35 pm, unused: sleep?" (Test-SleepNow) True
At "14:50" 300 $true; Rest "15:15"; $script:RestFor = "pair-b"; $script:NextStart = $script:RestUntil; Check "rest by day, unused, nothing else running: sleep?" (Test-SleepNow) True
At "14:50" 300 $true $null "a download"; Rest "15:15"; $script:RestFor = "pair-b"; $script:NextStart = $script:RestUntil; Check "rest by day beside a download: sleep?" (Test-SleepNow) False
At "14:50" 5; Rest "15:15"; $script:RestFor = "pair-b"; $script:NextStart = $script:RestUntil; Check "rest, but the PC was used 5 minutes ago: sleep?" (Test-SleepNow) False
At "23:50"; Rest "23:55"; $script:RestFor = "pair-b"; $script:NextStart = $script:RestUntil; Check "5 minutes of rest left: sleep?" (Test-SleepNow) False
# Who woke the PC (31 December 2026: asleep again at 4:51 pm while Ayman sat down; the idle time was still the old one).
function Woke([string]$Clock, [string]$AlarmClock) { $keep = $script:Now; $script:Now = [DateTime]::ParseExact("2026-12-28 $Clock", "yyyy-MM-dd HH:mm", $null); $script:AlarmAt = if ($AlarmClock) { [DateTime]::ParseExact("2026-12-28 $AlarmClock", "yyyy-MM-dd HH:mm", $null) } else { $null }; Set-Woke; $script:Now = $keep }
At "16:51" 600; Rest "17:09"; $script:RestFor = "pair-b"; $script:NextStart = $script:RestUntil; Woke "16:50" "17:09"; Check "woken by hand in a rest, a minute ago, idle time still old: sleep?" (Test-SleepNow) False
At "16:51" 600; Rest "17:30"; $script:RestFor = "pair-b"; $script:NextStart = $script:RestUntil; Woke "16:15" "17:30"; Check "woken by hand 36 minutes ago and unused since: sleep?" (Test-SleepNow) True
At "23:51" 600; $script:NothingFits = $true; $script:NextStart = $null; Woke "23:50" ""; Check "woken by hand at night, no alarm set: sleep?" (Test-SleepNow) False
At "23:51" 600; $script:NothingFits = $true; $script:NextStart = $null; Woke "23:50" "23:49"; Check "woken by the runner's own alarm, nothing fits: sleep?" (Test-SleepNow) True
At "23:51" 600; $script:NothingFits = $true; $script:NextStart = $null; Woke "23:50" "19:00"; Check "the alarm was hours ago, woken by hand: sleep?" (Test-SleepNow) False
$script:NothingFits = $false
At "14:50" 300 $true; Rest "15:15"; Check "second half by day after its rest, Trinity Away still in force" (Test-JobFits $pair[1] 9) True
At "14:50" 300 $true "20:30"; Rest "15:15"; Check "the same, back by 8:30 pm (25 + 309 minutes: 8:24)" (Test-JobFits $pair[1] 9) True
At "14:50" 300 $true "20:15"; Rest "15:15"; Check "the same, back by 8:15 pm" (Test-JobFits $pair[1] 9) False
# A pair of 256 and 276 minutes (their estimates 287 and 309), with its rest: 562.
$real = @((J "a" 287), (J "b" 309))
At "19:00"; Check "the pair at 7 pm fits the night with its rest" (Test-PairFitsNight $real[0] 9 $real[1] 9) True
At "21:25"; Check "at 9:25 pm (would end 6:47)" (Test-PairFitsNight $real[0] 9 $real[1] 9) True
At "21:40"; Check "at 9:40 pm (would end 7:02): not started" (Test-PairFitsNight $real[0] 9 $real[1] 9) False
At "23:00"; Check "a pair without history is not held back" (Test-PairFitsNight (J "a" 540) 9 (J "b" 540) 9) True
At "10:00" 10 $true "20:30"; Check "back by 8:30 pm: 287 + 30 + 309 = 626 minutes from 10 am" (Test-PairFitsBackBy $real[0] 9 $real[1] 9) True
At "10:10" 10 $true "20:30"; Check "from 10:10 am" (Test-PairFitsBackBy $real[0] 9 $real[1] 9) False
Write-Host "$n situations, $bad wrong"
if ($bad) { exit 1 }
