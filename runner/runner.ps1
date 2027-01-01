# Trinity job runner (CLAUDE.md, "PC job runner"; docs/runner-design.md).
#
# The copy that runs is C:\TrinityRunner\runner.ps1, installed by Ayman with
# Install-Runner.bat; changes to this file on GitHub reach the machine only
# when he installs again. It runs as the standard account trinity-runner,
# started by Windows at boot, in its own clone C:\TrinityRunner\repo.
# Every few minutes while the PC is awake it reads runner/queue.txt from the latest main, checks
# out exactly the commit Ayman approved (C:\TrinityRunner\approved.txt) and
# verifies its fingerprint, runs the first queued job for this machine with
# self-update off, and logs the result in the trinity-results repository.
# It writes only in C:\TrinityRunner\repo and C:\TrinityRunner\state.

param(
    [string]$RunnerDir = "C:\TrinityRunner",
    [string]$Data = "C:\Trinity",       # Ayman's folder: read-only for this account
    [int]$PollSeconds = 300,
    # Ayman needs the PC at 7 am every day (owner, 21 October): a job starts
    # only if it should end by this time; resumable tuning fills the gap.
    [string]$MorningDeadline = "06:55",
    [string]$MorningBack = "07:30",     # no new job between the deadline and this time
    [string]$EveningStart = "19:00",    # long jobs start only from here to the deadline (Ayman, 28 December 2026: 7 pm; 9 pm before)
    [string]$NightStart = "21:00",      # from here the PC sleeps by the night's rules (Test-SleepNow); before it by the day's
    [int]$RestMinutes = 30,             # after a job longer than $LongJobMinutes the PC rests (sleeps) this long (Ayman, 28 December 2026)
    [int]$LongJobMinutes = 90,          # "long": expected longer than this and not resumable
    [switch]$Once                       # one cycle, then exit (for testing)
)

$ErrorActionPreference = "Stop"
$StateDir = Join-Path $RunnerDir "state"
$Clone = Join-Path $RunnerDir "repo"
$TrinityUrl = "https://github.com/ayman803/trinity.git"
$ResultsUrl = "https://github.com/ayman803/trinity-results.git"
$ResultsDir = Join-Path $StateDir "results"
$Fingerprinted = @("scripts", "tools", "runner/jobs")
# Scripts that publish into trinity-results under the runner (the others
# would fail at the end, after hours of work, pushing to trinity).
$Ready = @("runner/jobs/hello.ps1", "scripts/calibrate.ps1", "scripts/timeuse.ps1", "scripts/forensics.ps1",
    "scripts/v2check.ps1", "scripts/threads.ps1", "tools/net/quantcheck.ps1", "tools/net/netloss.ps1",
    "scripts/sprt.ps1", "tools/net/kb16.ps1", "scripts/speedcheck.ps1", "tools/net/rescore.ps1")
# Read-only links from the clone to Ayman's data (reads only; Windows refuses writes).
$Links = @("data", "checkpoints", "syzygy", "sprt\coder2\data")
$ArgPattern = '^[A-Za-z0-9_.+/:=-]+$'
$IdPattern = '^[A-Za-z0-9_.-]+$'
$MinFreeStartGB = 50
$MinFreeRunGB = 30
$env:GIT_TERMINAL_PROMPT = "0"    # git never waits for typed input: nobody is there
$env:GCM_INTERACTIVE = "never"
$Identity = @("-c", "user.name=ayman803", "-c", "user.email=7761579+ayman803@users.noreply.github.com")
New-Item -ItemType Directory -Force -Path $StateDir | Out-Null
$Machine = (Get-Content -LiteralPath (Join-Path $RunnerDir "machine.txt") -TotalCount 1).Trim()
$JobsFile = Join-Path $StateDir "jobs.txt"      # "<id> <STATUS ...>", one line per change
$script:LastNote = ""

function Write-Log([string]$Text) {
    $line = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $Text"
    Add-Content -LiteralPath (Join-Path $StateDir "runner.log") -Value $line
    Write-Host $line
}

# Log a waiting reason once, not every cycle.
function Write-Note([string]$Text) {
    if ($Text -ne $script:LastNote) { Write-Log $Text; $script:LastNote = $Text }
}

function Invoke-Git([string]$Dir, [string[]]$GitArgs) {
    $old = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    try {
        $out = & git -C $Dir @GitArgs 2>&1 | ForEach-Object { "$_" }
        $code = $LASTEXITCODE
    } finally {
        $ErrorActionPreference = $old
    }
    if ($code -ne 0) { throw "git $($GitArgs -join ' ') failed: $($out -join ' ')" }
    return $out
}

function Get-FreeGB {
    return [Math]::Floor(([IO.DriveInfo]::new([IO.Path]::GetPathRoot($RunnerDir))).AvailableFreeSpace / 1GB)
}

# Fingerprint of everything a job can run at a commit: the list of files
# and their contents (git object ids) under scripts/, tools/, runner/jobs/.
# Approve-Scripts.ps1 computes it the same way.
function Get-Fingerprint([string]$Dir, [string]$Commit) {
    $list = Invoke-Git $Dir (@("ls-tree", "-r", $Commit, "--") + $Fingerprinted)
    $sha = [Security.Cryptography.SHA256]::Create()
    $hash = $sha.ComputeHash([Text.Encoding]::UTF8.GetBytes(($list -join "`n")))
    return ([BitConverter]::ToString($hash) -replace "-", "")
}

# approved.txt: "commit | <sha> | <fingerprint>" and "limit | <script> | <hours>".
function Get-Approval {
    $a = [pscustomobject]@{ Commit = ""; Fingerprint = ""; Limits = @{} }
    $file = Join-Path $RunnerDir "approved.txt"
    if (-not (Test-Path -LiteralPath $file)) { return $a }
    foreach ($l in Get-Content -LiteralPath $file) {
        $f = @($l -split '\|' | ForEach-Object { $_.Trim() })
        if ($f.Count -lt 3) { continue }
        if ($f[0] -eq "commit") { $a.Commit = $f[1]; $a.Fingerprint = $f[2] }
        elseif ($f[0] -eq "limit") { $a.Limits[$f[1]] = [double]$f[2] }
    }
    return $a
}

# The queue comes from the latest main: "id | machine | script | arguments".
function Get-Queue {
    $jobs = @()
    $text = Invoke-Git $Clone @("show", "origin/main:runner/queue.txt")
    foreach ($l in $text) {
        if ($l -match '^\s*#' -or -not $l.Trim()) { continue }
        $f = @($l -split '\|' | ForEach-Object { $_.Trim() })
        if ($f.Count -lt 3) { continue }
        $jobArgs = @()
        if ($f.Count -ge 4 -and $f[3]) { $jobArgs = @($f[3] -split '\s+' | Where-Object { $_ }) }
        # An optional fifth field "with-next" marks the first half of a
        # pair: see Test-PairFitsBackBy (21 December 2026).
        $withNext = ($f.Count -ge 5 -and $f[4] -eq "with-next")
        $jobs += [pscustomobject]@{ Id = $f[0]; Machine = $f[1]; Script = $f[2]; Args = $jobArgs; WithNext = $withNext; PartnerId = "" }
    }
    # The partner of a "with-next" job is the job on the next line.
    for ($i = 0; $i -lt $jobs.Count - 1; $i++) {
        if ($jobs[$i].WithNext -and $jobs[$i + 1].Machine -eq $jobs[$i].Machine) { $jobs[$i].PartnerId = $jobs[$i + 1].Id }
    }
    return $jobs
}

function Get-JobStatus {
    $status = @{}
    $script:Disturbed = @{}
    if (Test-Path -LiteralPath $JobsFile) {
        foreach ($l in Get-Content -LiteralPath $JobsFile) {
            $id, $rest = $l -split ' ', 2
            if ($id) { $status[$id] = $rest }
            if ($id -and $rest -like "DISTURBED*") { $script:Disturbed[$id] = 1 + $(if ($script:Disturbed.ContainsKey($id)) { $script:Disturbed[$id] } else { 0 }) }
        }
    }
    return $status
}

# A job still to run: never started, stopped because Ayman came back (at
# most 3 such stops; after that it is reported and left), or a resumable
# training run that paused at a checkpoint (PAUSED: it continues later,
# with no limit, since a pause loses at most 50 superbatches).
function Test-JobPending($Status, [string]$Id) {
    if (-not $Status.ContainsKey($Id)) { return $true }
    if ($Status[$Id] -like "PAUSED*") { return $true }
    return ($Status[$Id] -like "DISTURBED*" -and $script:Disturbed[$Id] -lt 3)
}

# Resumable training (16 November): a kb16.ps1 run with -Resume (not a dry
# run) saves a checkpoint every 50 superbatches and continues from the
# newest one, so, like resumable tuning, it may start in any idle slot of
# an hour or more (day or night), is told how many minutes it has
# (-Minutes), pauses at a checkpoint before the deadline (exit code 3) and
# continues at the next slot.
function Test-ResumableTraining($Job) {
    return ($Job.Script -eq "tools/net/kb16.ps1" -and $Job.Args -contains "-Resume" -and $Job.Args -notcontains "-DryRun")
}

# The value after a job argument such as -Superbatches, or $null.
function Get-JobArg($Job, [string]$Name) {
    $i = [array]::IndexOf(@($Job.Args), $Name)
    if ($i -ge 0 -and $i + 1 -lt $Job.Args.Count) { return $Job.Args[$i + 1] }
    return $null
}

function Set-JobStatus([string]$Id, [string]$Status) {
    Add-Content -LiteralPath $JobsFile -Value "$Id $Status"
}

# Append a line to runner/log/<machine>.txt in trinity-results (and the
# job's output to runner/output/<id>.txt), then push.
# trinity-results is public: no user names, personal paths or device ids.
function Get-Scrubbed([string]$Text) {
    $t = $Text -replace '(?i)C:\\Users\\[^\\\s]+', 'C:\Users\<user>' -replace '(?i)GPU-[0-9a-f-]{36}', 'GPU-<id>'
    if ($env:COMPUTERNAME) { $t = $t -replace [regex]::Escape($env:COMPUTERNAME), '<pc>' }
    return $t
}

function Publish-Log([string]$Line, [string]$JobId = "", [string[]]$Output = @()) {
    $Line = Get-Scrubbed $Line
    $Output = @($Output | ForEach-Object { Get-Scrubbed $_ })
    for ($try = 1; $try -le 3; $try++) {
        try {
            if (-not (Test-Path -LiteralPath (Join-Path $ResultsDir ".git"))) { Invoke-Git $StateDir @("clone", "-q", $ResultsUrl, $ResultsDir) | Out-Null }
            Invoke-Git $ResultsDir @("pull", "-q", "--rebase", "origin", "main") | Out-Null
            $logRel = "runner/log/$Machine.txt"
            $logPath = Join-Path $ResultsDir $logRel
            New-Item -ItemType Directory -Force -Path (Split-Path $logPath) | Out-Null
            Add-Content -LiteralPath $logPath -Value "$(Get-Date -Format 'yyyy-MM-dd HH:mm') $Line"
            Invoke-Git $ResultsDir @("add", $logRel) | Out-Null
            if ($JobId -and $Output.Count -gt 0) {
                $outRel = "runner/output/$JobId.txt"
                $outPath = Join-Path $ResultsDir $outRel
                New-Item -ItemType Directory -Force -Path (Split-Path $outPath) | Out-Null
                Set-Content -LiteralPath $outPath -Value $Output
                Invoke-Git $ResultsDir @("add", $outRel) | Out-Null
            }
            Invoke-Git $ResultsDir ($Identity + @("commit", "-q", "-m", "Runner ($Machine): $Line")) | Out-Null
            Invoke-Git $ResultsDir @("push", "-q", "origin", "HEAD:main") | Out-Null
            return
        } catch {
            Write-Log "Could not save the log in trinity-results (try $try of 3): $($_.Exception.Message)"
            try { Invoke-Git $ResultsDir @("reset", "-q", "--hard", "origin/main") | Out-Null } catch { }
            Start-Sleep -Seconds 20
        }
    }
}

# Windows wants to restart (an update): start nothing until Ayman restarts.
function Test-RestartPending {
    return (Test-Path "HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired") -or
        (Test-Path "HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending")
}

# Ayman's own Trinity windows (or anything else of Trinity's) running.
function Test-Busy {
    return [bool](Get-Process -Name @("trinity*", "fastchess*", "bullet-utils*", "cargo", "rustc") -ErrorAction SilentlyContinue)
}

# The runner's own clone, with read-only links to Ayman's big folders.
function Initialize-Clone {
    if (-not (Test-Path -LiteralPath (Join-Path $Clone ".git"))) {
        Write-Log "Making the runner's own copy of trinity (one time)"
        Invoke-Git $RunnerDir @("clone", "-q", $TrinityUrl, $Clone) | Out-Null
    }
    foreach ($l in $Links) {
        $link = Join-Path $Clone $l
        $target = Join-Path $Data $l
        if ((Test-Path -LiteralPath $target) -and -not (Test-Path -LiteralPath $link)) {
            New-Item -ItemType Directory -Force -Path (Split-Path $link) | Out-Null
            & cmd.exe /c mklink /J "$link" "$target" | Out-Null
        }
    }
    # Calibration opponents Ayman saved by hand: refreshed into the clone (the
    # job may add its own builds there) from the installer's copy in
    # $RunnerDir\opponents (this account cannot read Ayman's folder), compared by
    # fingerprint so a changed opponent is never left stale.
    $from = Join-Path $RunnerDir "opponents"
    if (-not (Test-Path -LiteralPath $from)) { $from = Join-Path $Data "sprt\opponents" }
    $to = Join-Path $Clone "sprt\opponents"
    try {
        if (Test-Path -LiteralPath $from) {
            New-Item -ItemType Directory -Force -Path $to | Out-Null
            foreach ($f in Get-ChildItem -LiteralPath $from -Filter "*.exe" -File) {
                $dest = Join-Path $to $f.Name
                $same = (Test-Path -LiteralPath $dest) -and
                    ((Get-FileHash -LiteralPath $dest -Algorithm SHA256).Hash -eq (Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash)
                if (-not $same) { Copy-Item -LiteralPath $f.FullName -Destination $dest -Force; Write-Log "Calibration opponent refreshed: $($f.Name)" }
            }
        }
    } catch {
        Write-Note "Could not refresh the calibration opponents from ${from}: $($_.Exception.Message). Calibrations use the copies already in the runner's folder; reinstall the runner to refresh them."
    }
}

# Minutes since Ayman last used the keyboard or mouse, from the idle beacon
# that runs in his own account (runner\beacon.ps1, task "Trinity Idle
# Beacon"; this account can only read its file). $null when the beacon has
# not written for 3 minutes (not signed in, or the beacon stopped): unknown.
$BeaconFile = Join-Path $RunnerDir "beacon\last-input.txt"
function Get-IdleMinutes {
    try {
        if (-not (Test-Path -LiteralPath $BeaconFile)) { return $null }
        $parts = ([IO.File]::ReadAllText($BeaconFile)).Trim() -split ' '
        if ($parts.Count -ne 2) { return $null }
        $styles = [Globalization.DateTimeStyles]::AdjustToUniversal -bor [Globalization.DateTimeStyles]::AssumeUniversal
        $last = [DateTime]::Parse($parts[0], [Globalization.CultureInfo]::InvariantCulture, $styles)
        $written = [DateTime]::Parse($parts[1], [Globalization.CultureInfo]::InvariantCulture, $styles)
        $now = [DateTime]::UtcNow
        if (($now - $written).TotalMinutes -gt 3) { return $null }
        return [Math]::Max(0, ($now - $last).TotalMinutes)
    } catch { return $null }
}

# "Trinity Away" (owner, 12 November): Ayman clicks the desktop button
# when he leaves (it touches $RunnerDir\beacon\away.txt). Until he next uses
# the keyboard or mouse (input in the first 10 minutes after the click, such
# as the click itself or finishing up before leaving, does not count), or
# for at most 24 hours, real jobs start after 5 minutes without use instead
# of 30, and long jobs need not wait for the evening. Only with a working beacon: if it is silent, the
# 11 pm rule below applies as before.
$AwayFile = Join-Path $RunnerDir "beacon\away.txt"
# "Back by" time (owner with the advisor, 21 December 2026, after a morning
# Trinity Away was still in force at 2:20 pm and a run of four and a half
# hours started before Ayman came back). The button may write the time he
# expects to be back as the file's second line, "backby yyyy-MM-ddTHH:mm",
# his local time (away.ps1). Until then a job starts only if it should be
# finished by that time (Get-JobDeadline). When the time comes Trinity Away
# is over, as if he had come back: the ordinary rules apply again (long
# jobs from the evening), so nothing long starts in the day behind him.
function Get-AwayBackBy {
    try {
        if (-not (Test-Path -LiteralPath $AwayFile)) { return $null }
        foreach ($l in @(Get-Content -LiteralPath $AwayFile)) {
            if ("$l" -match '^\s*backby\s+(\d{4}-\d\d-\d\dT\d\d:\d\d)\s*$') {
                return [DateTime]::ParseExact($Matches[1], "yyyy-MM-ddTHH:mm", [Globalization.CultureInfo]::InvariantCulture)
            }
        }
    } catch { }
    return $null
}
function Test-Away {
    try {
        if (-not (Test-Path -LiteralPath $AwayFile)) { return $false }
        $click = (Get-Item -LiteralPath $AwayFile).LastWriteTimeUtc
        $now = [DateTime]::UtcNow
        if (($now - $click).TotalHours -gt 24) { return $false }
        $back = Get-AwayBackBy
        if ($null -ne $back -and (Get-Date) -ge $back) { return $false }
        $idle = Get-IdleMinutes
        if ($null -eq $idle) { return $false }
        return ($now.AddMinutes(-$idle) -le $click.AddMinutes(10))
    } catch { return $false }
}

# Real jobs start only when the PC is free for them (owner and advisor,
# 19 October): 30 minutes without keyboard or mouse use, at any hour (5
# minutes after "Trinity Away"). If the beacon is silent (idle time
# unknown), only between 11 pm and 7 am.
function Test-PcFree {
    $idle = Get-IdleMinutes
    if ($null -ne $idle) { return ($idle -ge 30 -or ($idle -ge 5 -and (Test-Away))) }
    Write-Note "Idle time unknown (the idle beacon has not written for 3 minutes); real jobs wait for 11 pm."
    $h = (Get-Date).Hour
    return ($h -ge 23 -or $h -lt 7)
}

# Just after the PC woke by a timer the beacon has not written yet: hold
# the PC awake and give it up to 90 seconds, or a job due now would wait
# while Windows puts the PC back to sleep. Done before anything is chosen
# (28 December 2026): Trinity Away is unknown without the beacon, and a long
# job by day would be passed over after its rest.
function Wait-Beacon {
    if (-not $script:WokeAt -or ((Get-Date) - $script:WokeAt).TotalMinutes -ge 3) { return }
    if ($null -ne (Get-IdleMinutes)) { return }
    Set-Awake $true
    for ($i = 0; $i -lt 18 -and $null -eq (Get-IdleMinutes); $i++) { Start-Sleep -Seconds 5 }
}

# Check out exactly the approved commit. Returns $false (and says why) if
# there is no valid approval.
function Select-ApprovedCommit($Approval) {
    if (-not $Approval.Commit) { Write-Note "Waiting: nothing approved yet; Ayman runs Approve-Scripts."; return $false }
    $fp = Get-Fingerprint $Clone $Approval.Commit
    if ($fp -ne $Approval.Fingerprint) { Write-Note "Waiting: the approved commit's fingerprint does not match; Ayman runs Approve-Scripts again."; return $false }
    Invoke-Git $Clone @("checkout", "-q", "--force", "--detach", $Approval.Commit) | Out-Null
    return $true
}

function Stop-Tree([int]$ProcessId) {
    $old = $ErrorActionPreference; $ErrorActionPreference = "Continue"
    try { & taskkill.exe /PID $ProcessId /T /F 2>&1 | Out-Null } finally { $ErrorActionPreference = $old }
}

function Invoke-Job($Job, $Hours, [string]$Commit) {
    $short = $Commit.Substring(0, [Math]::Min(10, $Commit.Length))
    $scriptPath = Join-Path $Clone $Job.Script
    $runArgs = @($Job.Args)
    if ((Get-Content -LiteralPath $scriptPath -Raw) -match '\[switch\]\$NoUpdate') { $runArgs += "-NoUpdate" }
    $ps = Join-Path $env:SystemRoot "System32\WindowsPowerShell\v1.0\powershell.exe"
    $out = Join-Path $StateDir "job-$($Job.Id).out.txt"
    $err = Join-Path $StateDir "job-$($Job.Id).err.txt"
    $psArgs = @("-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-File", $scriptPath) + $runArgs
    Set-Awake $true
    Set-JobStatus $Job.Id "STARTED"
    Write-Log "Starting $($Job.Id): $($Job.Script) $($runArgs -join ' ') (limit $Hours h)"
    Publish-Log "STARTED $($Job.Id): $($Job.Script) $($runArgs -join ' ') (approved commit $short)"
    $started = Get-Date
    $env:TRINITY_RESULTS_DIR = $ResultsDir   # job scripts publish into trinity-results (scripts/common.ps1)
    $env:TRINITY_NO_UPDATE = "1"             # and never pull newer code mid-job
    $p = Start-Process -FilePath $ps -ArgumentList $psArgs -WorkingDirectory $Clone -PassThru -NoNewWindow `
        -RedirectStandardOutput $out -RedirectStandardError $err
    $null = $p.Handle   # keeps the exit code available after the process ends
    $deadline = $started.AddHours($Hours)
    $reason = ""
    while (-not $p.HasExited) {
        Start-Sleep -Seconds 30
        if ((Get-Date) -gt $deadline) { $reason = "STOPPED (over the $Hours h limit)"; Stop-Tree $p.Id; break }
        if ((Get-FreeGB) -lt $MinFreeRunGB) { $reason = "STOPPED (under $MinFreeRunGB GB free)"; Stop-Tree $p.Id; break }
        # The PC is Ayman's again as soon as he uses it: the job stops, does
        # not count, and runs again from the start later (at most 3 times).
        $idle = Get-IdleMinutes
        if ($Job.Script -ne "runner/jobs/hello.ps1" -and $null -ne $idle -and $idle -lt 1) {
            $reason = "DISTURBED (keyboard or mouse used; stopped, not counted, runs again later)"
            Stop-Tree $p.Id
            break
        }
    }
    $p.WaitForExit()
    if ($reason -and $Job.Script -eq "scripts/calibrate.ps1") {
        # A stopped calibration's partial games must not be read later as the
        # newest calibration (time use, forensics): moved aside, in our own clone.
        $res = Join-Path $Clone "sprt\results"
        $aside = Join-Path $res "incomplete"
        New-Item -ItemType Directory -Force -Path $aside | Out-Null
        Get-ChildItem -LiteralPath $res -File -Filter "*_calibration_*" -ErrorAction SilentlyContinue |
            Where-Object { $_.LastWriteTime -ge $started } |
            ForEach-Object { Move-Item -LiteralPath $_.FullName -Destination $aside -Force }
    }
    $minutes = [Math]::Round(((Get-Date) - $started).TotalMinutes)
    if ((Test-ResumableTraining $Job) -and $reason -like "DISTURBED*") { $reason = "PAUSED (keyboard or mouse used; continues from its last checkpoint later)" }
    if ((Test-ResumableTraining $Job) -and $reason -like "STOPPED (over*") { $reason = "PAUSED (at the $Hours h limit; continues from its last checkpoint later)" }
    $status = if ($reason) { $reason } elseif ($p.ExitCode -eq 0) { "DONE" } elseif ($p.ExitCode -eq 3 -and (Test-ResumableTraining $Job)) { "PAUSED (part done before the deadline; continues later)" } else { "FAILED (exit code $($p.ExitCode))" }
    Set-JobStatus $Job.Id $status
    $script:JobSinceSleep = $true
    # The rest after a long job; not when Ayman is back at the PC.
    if ($minutes -gt $LongJobMinutes -and $reason -notlike "*keyboard or mouse used*") { $script:RestUntil = (Get-Date).AddMinutes($RestMinutes) }
    Write-Log "$status $($Job.Id) after $minutes min"
    $tail = @()
    foreach ($f in @($out, $err)) { if (Test-Path -LiteralPath $f) { $tail += @(Get-Content -LiteralPath $f -Tail 80) } }
    Publish-Log "$status $($Job.Id) after $minutes min (approved commit $short)" $Job.Id $tail
}

function Invoke-Cycle {
    $script:NothingFits = $false
    $script:NextStart = $null
    $script:EveningHold = $null
    $script:RestFor = ""
    Wait-Beacon
    if (Test-Path -LiteralPath (Join-Path $RunnerDir "STOP")) { Set-NextAlarm $null; Write-Note "Stopped by the STOP switch; starting nothing new."; return $false }
    if (Test-RestartPending) { Write-Note "Waiting: Windows wants to restart; restart the machine when convenient."; return $false }
    if ((Get-FreeGB) -lt $MinFreeStartGB) { Write-Note "Waiting: under $MinFreeStartGB GB free on the disk."; return $false }
    if (Test-Busy) { Write-Note "Waiting: another Trinity program is running on this machine."; return $false }
    Initialize-Clone
    Invoke-Git $Clone @("fetch", "-q", "--prune", "origin") | Out-Null
    $status = Get-JobStatus
    $pending = @(Get-Queue | Where-Object { $_.Machine -eq $Machine -and (Test-JobPending $status $_.Id) })
    if ($pending.Count -eq 0) { $script:NothingFits = $true; Set-NextAlarm $null; Write-Note "Queue empty for '$Machine'."; return $false }
    $approval = Get-Approval
    if (-not (Select-ApprovedCommit $approval)) { return $false }
    # On every check, also while the PC is in use or a job is about to
    # start: Ayman presses Sleep himself, and then only an alarm that is
    # already set can wake the PC for the next job (28 December 2026).
    Set-NextAlarm (Get-NextAlarm $pending $approval.Limits)
    # The first queued job that can finish before the morning deadline
    # (the hello test always fits); later resumable tuning may fill the gap.
    if (Test-MorningQuiet) { Write-Note "Waiting: the PC is Ayman's from $MorningDeadline to $MorningBack."; return $false }
    # Jobs that cannot pause go first, whatever the order of the queue
    # file; resumable tuning and training fill what they leave (advisor
    # and owner, 23 December 2026: training by day never takes a night
    # pair's place, also when a pair is added to the file after it).
    $script:EveningHold = Get-EveningHold $pending $approval.Limits
    $pending = @(Get-ChoosingOrder $pending)
    $next = $null
    $heldBack = @{}
    foreach ($job in $pending) {
        if ($heldBack.ContainsKey($job.Id)) { continue }
        $hours = if ($approval.Limits.ContainsKey($job.Script)) { [double]$approval.Limits[$job.Script] } else { 8 }
        # The first half of a pair ("with-next" in the queue) does not start
        # before a "Back by" time unless its partner fits behind it too;
        # the partner is then not started alone either. A partner that has
        # already run puts no condition on the first half.
        if ($job.PartnerId) {
            $partner = @($pending | Where-Object { $_.Id -eq $job.PartnerId })[0]
            if ($partner) {
                $partnerHours = if ($approval.Limits.ContainsKey($partner.Script)) { [double]$approval.Limits[$partner.Script] } else { 8 }
                if (-not (Test-PairFitsBackBy $job $hours $partner $partnerHours) -or -not (Test-PairFitsNight $job $hours $partner $partnerHours)) { $heldBack[$partner.Id] = $true; continue }
            }
        }
        if ($job.Script -eq "runner/jobs/hello.ps1" -or (Test-JobFits $job $hours)) { $next = $job; break }
    }
    if (-not $next) {
        $script:NothingFits = $true
        $script:NextStart = Get-NextStart $pending $approval.Limits
        $first = $pending[0]
        $backBy = if (Test-Away) { Get-AwayBackBy } else { $null }
        if ($null -ne $backBy -and $backBy -lt (Get-MorningDeadline)) {
            Write-Note "Waiting: Trinity Away says back by $($backBy.ToString('HH:mm')); $($first.Id) would not be finished by then, so it is not started."
        } elseif (-not (Test-Evening) -and -not (Test-Away) -and $first.Args -notcontains "-Tune" -and -not (Test-ResumableTraining $first)) {
            Write-Note "Waiting: $($first.Id) is a long job; long jobs start from $EveningStart (if they finish by $MorningDeadline)."
        } else {
            Write-Note "Waiting: $($first.Id) would not finish before $MorningDeadline; it starts after $MorningBack."
        }
        return $false
    }
    if ($next.Id -ne $pending[0].Id) { Write-Note "$($pending[0].Id) would not finish before $((Get-JobDeadline).ToString('HH:mm')); running $($next.Id) first." }
    $problem = ""
    if ($next.Id -notmatch $IdPattern) { $problem = "bad job id" }
    elseif ($Ready -notcontains $next.Script) { $problem = "script not cleared for the runner: $($next.Script)" }
    elseif (-not (Test-Path -LiteralPath (Join-Path $Clone $next.Script))) { $problem = "script not in the approved commit: $($next.Script)" }
    else { foreach ($a in $next.Args) { if ($a -notmatch $ArgPattern) { $problem = "argument not allowed: $a" } } }
    if ($problem) {
        Set-JobStatus $next.Id "REFUSED ($problem)"
        Write-Log "REFUSED $($next.Id): $problem"
        Publish-Log "REFUSED $($next.Id): $problem"
        return $true
    }
    if (-not $approval.Limits.ContainsKey($next.Script)) {
        Write-Note "Waiting: no time limit approved for $($next.Script) (job $($next.Id)); Ayman runs Approve-Scripts."
        return $false
    }
    if ($next.Script -ne "runner/jobs/hello.ps1" -and -not (Test-PcFree)) {
        Write-Note "Waiting: $($next.Id) starts after 30 minutes without keyboard or mouse use (5 after 'Trinity Away')."
        return $false
    }
    # The rest after a long job (also between the halves of a pair): the
    # job is known, the PC sleeps first (Test-SleepNow) and wakes for it.
    if ((Get-RestLeft) -gt 0 -and $next.Script -ne "runner/jobs/hello.ps1") {
        $script:RestFor = $next.Id
        $script:NextStart = $script:RestUntil
        Write-Note "Resting until $($script:RestUntil.ToString('HH:mm')) after a long job; then $($next.Id)."
        return $false
    }
    $script:LastNote = ""
    $next = [pscustomobject]@{ Id = $next.Id; Machine = $next.Machine; Script = $next.Script; Args = @(Get-FittedArgs $next ([double]$approval.Limits[$next.Script])) }
    Invoke-Job $next $approval.Limits[$next.Script] $approval.Commit
    return $true
}

# --- the 7 am deadline (owner and advisor, 21 October) ---------------------
# Job "kind": the script and its arguments without the version (-Ref x),
# -NoUpdate and the tuning length (-Minutes x), so that every calibration of
# the same size counts as one kind whatever version it measures.
function Get-JobKind([string]$Script, [string[]]$JobArgs) {
    $kept = @(); $skip = $false
    foreach ($a in $JobArgs) {
        if ($skip) { $skip = $false; continue }
        if ($a -eq "-Ref" -or $a -eq "-Minutes") { $skip = $true; continue }
        if ($a -eq "-NoUpdate") { continue }
        $kept += $a
    }
    return (@($Script) + $kept) -join " "
}

# Expected minutes for a job: the longest of its kind's last 3 finished
# runs in this machine's runner log, plus 10% and 5 minutes; with no
# history, the approved time limit (the safe side).
function Get-ExpectedMinutes($Job, [double]$LimitHours) {
    $kind = Get-JobKind $Job.Script $Job.Args
    $log = Join-Path $StateDir "runner.log"
    $kinds = @{}; $done = @()
    if (Test-Path -LiteralPath $log) {
        foreach ($l in Get-Content -LiteralPath $log) {
            if ($l -match '^\S+ \S+ Starting (\S+): (\S+) ?(.*) \(limit ') {
                $kinds[$Matches[1]] = Get-JobKind $Matches[2] @($Matches[3] -split '\s+' | Where-Object { $_ })
            } elseif ($l -match '^\S+ \S+ DONE (\S+) after (\d+) min') {
                if ($kinds[$Matches[1]] -eq $kind) { $done += [int]$Matches[2] }
            }
        }
    }
    # A dry run is short whatever its script's limit (advisor, 14 November:
    # the 10-minute resume dry run waited for 9 pm as a "long" job).
    if ($done.Count -eq 0 -and $Job.Args -contains "-DryRun") { return 30 }
    # Training with no history: about 0.5 minute per superbatch with 8 king
    # buckets, 0.7 with 16 (the runs of 31 October to 14 November), plus 10%
    # and 20 minutes for the builds and the bench; never above the limit.
    if ($done.Count -eq 0 -and $Job.Script -eq "tools/net/kb16.ps1") {
        $sb = Get-JobArg $Job "-Superbatches"; $sb = if ($sb) { [int]$sb } else { 600 }
        $stop = Get-JobArg $Job "-StopAt"; $stop = if ($stop) { [int]$stop } else { 0 }
        $todo = if ($stop -gt 0) { $stop } else { $sb }
        if ((Get-JobArg $Job "-From") -and $stop -gt $sb) { $todo = $stop - $sb }
        $per = if ((Get-JobArg $Job "-KingBuckets") -eq "8") { 0.5 } else { 0.7 }
        # A 2048-neuron network: 72 seconds per superbatch (the October run).
        if ((Get-JobArg $Job "-Hidden") -eq "2048") { $per = 1.2 }
        return [Math]::Min([Math]::Round($LimitHours * 60), [Math]::Round($todo * $per * 1.1 + 20))
    }
    if ($done.Count -eq 0) { return [Math]::Round($LimitHours * 60) }
    $recent = @($done | Select-Object -Last 3)
    return [Math]::Round(($recent | Measure-Object -Maximum).Maximum * 1.1 + 5)
}

# The next morning deadline after now.
function Get-MorningDeadline($At = $null) {
    $now = if ($null -ne $At) { [DateTime]$At } else { Get-Date }
    $d = [DateTime]::ParseExact($MorningDeadline, "HH:mm", $null)
    $t = $now.Date.AddHours($d.Hour).AddMinutes($d.Minute)
    if ($t -le $now) { $t = $t.AddDays(1) }
    return $t
}

# The time a job started now must be finished by: the morning deadline, or
# sooner the "Back by" time of an active Trinity Away. For a later start
# ($At) only the morning deadline counts: nobody can know Trinity Away for
# a later hour.
function Get-JobDeadline($At = $null) {
    $now = if ($null -ne $At) { [DateTime]$At } else { Get-Date }
    $deadline = Get-MorningDeadline $now
    if ($null -eq $At -and (Test-Away)) {
        $back = Get-AwayBackBy
        if ($null -ne $back -and $back -gt $now -and $back -lt $deadline) { $deadline = $back }
    }
    return $deadline
}

# Resumable jobs (tuning with -Tune, training with -Resume) never take the
# place of a job that cannot pause (advisor and owner, 23 December 2026: a
# wide network is trained in daytime slots, and "it never displaces a night
# pair"). Two parts. (1) Get-ChoosingOrder: when choosing, the jobs that
# cannot pause come first, in the order of the queue file, then the
# resumable ones in theirs; so a pair added to the file after a training
# line still starts before it. (2) Get-EveningHold: by day, while a long
# job that cannot pause is waiting for the evening start and would fit
# there, a resumable job has to end by the evening start instead of the
# morning deadline (before this, training started on an idle afternoon was
# given up to 8.5 hours and ran past 9 pm, and the pair behind it no
# longer fitted before 6:55 am).
function Test-ResumableJob($Job) {
    return ($Job.Args -contains "-Tune" -or (Test-ResumableTraining $Job))
}

function Get-ChoosingOrder($Pending) {
    return @(@($Pending | Where-Object { -not (Test-ResumableJob $_) }) + @($Pending | Where-Object { Test-ResumableJob $_ }))
}

# Today's evening start, when it is day now and a queued long job that
# cannot pause could start there; otherwise $null.
function Get-EveningHold($Pending, $Limits) {
    $now = Get-Date
    if (Test-Evening $now) { return $null }
    $e = [DateTime]::ParseExact($EveningStart, "HH:mm", $null)
    $t = $now.Date.AddHours($e.Hour).AddMinutes($e.Minute)
    if ($t -le $now) { return $null }
    foreach ($job in $Pending) {
        if ($job.Script -eq "runner/jobs/hello.ps1" -or (Test-ResumableJob $job)) { continue }
        $hours = if ($Limits.ContainsKey($job.Script)) { [double]$Limits[$job.Script] } else { 8 }
        if ((Get-ExpectedMinutes $job $hours) -gt $LongJobMinutes -and (Test-JobFits $job $hours $t)) { return $t }
    }
    return $null
}

# The time a resumable job started now must end by: the job deadline, or
# sooner the evening hold found for this cycle. For a later start ($At)
# only the ordinary deadline counts.
function Get-ResumableDeadline($At = $null) {
    $deadline = Get-JobDeadline $At
    if ($null -eq $At -and $null -ne $script:EveningHold -and $script:EveningHold -lt $deadline) { $deadline = $script:EveningHold }
    return $deadline
}

# A pair (the wide network's same-night pairs, December 2026) is two runs
# that count only when played one after the other in one sitting. With a
# "Back by" time in force, the first half is started only if both halves
# should be finished by that time; otherwise half a pair would be played
# for nothing and the queue would be left out of step. Against the morning
# deadline nothing changes: there the first half still starts whenever it
# fits by itself, as before.
function Test-PairFitsBackBy($Job, [double]$LimitHours, $Partner, [double]$PartnerLimitHours) {
    if (-not (Test-Away)) { return $true }
    $back = Get-AwayBackBy
    $now = Get-Date
    if ($null -eq $back -or $back -le $now -or $back -ge (Get-MorningDeadline $now)) { return $true }
    $first = Get-ExpectedMinutes $Job $LimitHours
    $needed = (Get-RestLeft) + $first + $(if ($first -gt $LongJobMinutes) { $RestMinutes } else { 0 }) + (Get-ExpectedMinutes $Partner $PartnerLimitHours)
    return ($needed -le ($back - $now).TotalMinutes)
}

# The same against the morning deadline (28 December 2026, with the rest
# between the halves; the referee's point): a first half whose partner could
# not follow it the same night is half a pair for nothing. Judged by the
# runs' own lengths without the 10% and 5 minutes each that a single job's
# estimate carries, or a pair of nine hours would be refused from 8 pm on.
# A kind of job with no history (its estimate is the time limit) is not
# held back by this.
function Test-PairFitsNight($Job, [double]$LimitHours, $Partner, [double]$PartnerLimitHours) {
    $a = Get-ExpectedMinutes $Job $LimitHours
    $b = Get-ExpectedMinutes $Partner $PartnerLimitHours
    if ($a -ge $LimitHours * 60 -or $b -ge $PartnerLimitHours * 60) { return $true }
    $now = Get-Date
    $needed = (Get-RestLeft) + ($a - 5) / 1.1 + $(if ($a -gt $LongJobMinutes) { $RestMinutes } else { 0 }) + ($b - 5) / 1.1
    return ($needed -le ((Get-MorningDeadline $now) - $now).TotalMinutes)
}

# Minutes left of the rest after a long job (Ayman, 28 December 2026: "I
# want pc to sleep between tasks"); 0 when there is none.
function Get-RestLeft {
    if ($null -eq $script:RestUntil) { return 0 }
    return [Math]::Max(0, ($script:RestUntil - (Get-Date)).TotalMinutes)
}

# Between the deadline and $MorningBack: the PC is Ayman's; nothing starts.
function Test-MorningQuiet {
    $now = Get-Date
    $a = [DateTime]::ParseExact($MorningDeadline, "HH:mm", $null)
    $b = [DateTime]::ParseExact($MorningBack, "HH:mm", $null)
    $start = $now.Date.AddHours($a.Hour).AddMinutes($a.Minute)
    $end = $now.Date.AddHours($b.Hour).AddMinutes($b.Minute)
    return ($now -ge $start -and $now -lt $end)
}

# Can this job start now and be done by the deadline? A tuning job
# (calibrate.ps1 -Tune) is resumable: it fits if at least 30 minutes are
# left, and its -Minutes is cut to end by the deadline (Get-FittedArgs).
# With $At: could it start at that later time? ("Trinity Away" counts only
# for now: nobody can know it for a later hour.)
function Test-JobFits($Job, [double]$LimitHours, $At = $null) {
    $now = if ($null -ne $At) { [DateTime]$At } else { Get-Date }
    $left = ((Get-JobDeadline $At) - $now).TotalMinutes
    $leftResumable = ((Get-ResumableDeadline $At) - $now).TotalMinutes
    # A job that has to wait for the end of the rest has that much less time.
    if ($null -eq $At) { $rest = Get-RestLeft; $left -= $rest; $leftResumable -= $rest }
    if ($Job.Args -contains "-Tune") { return ($leftResumable - 20 -ge 30) }
    if (Test-ResumableTraining $Job) { return ($leftResumable - 25 -ge 60) }
    $expected = Get-ExpectedMinutes $Job $LimitHours
    $away = if ($null -ne $At) { $false } else { Test-Away }
    if ($expected -gt $LongJobMinutes -and -not (Test-Evening $now) -and -not $away) { return $false }
    return ($expected -le $left)
}

# The next time a queued job could start when none can start now (owner,
# 30 November): the coming evening start (long jobs) or the end of Ayman's
# morning half hour (short and resumable ones), whichever comes first and
# lets a queued job fit. $null when nothing queued could start at either.
function Get-NextStart($Pending, $Limits) {
    $now = Get-Date
    $times = @()
    foreach ($clock in @($EveningStart, $MorningBack)) {
        $c = [DateTime]::ParseExact($clock, "HH:mm", $null)
        $t = $now.Date.AddHours($c.Hour).AddMinutes($c.Minute)
        if ($t -le $now) { $t = $t.AddDays(1) }
        $times += $t
    }
    foreach ($t in ($times | Sort-Object)) {
        foreach ($job in $Pending) {
            $hours = if ($Limits.ContainsKey($job.Script)) { [double]$Limits[$job.Script] } else { 8 }
            if ($job.Script -eq "runner/jobs/hello.ps1" -or (Test-JobFits $job $hours $t)) { return $t }
        }
    }
    return $null
}

# When the PC should wake by itself if it is put to sleep right now
# (advisor's note, 28 December 2026: Ayman presses Sleep when he steps
# away; the runner set its alarm only on its own way to sleep, so the
# evening start was missed and a pair no longer fitted before 6:55 am).
# The next start as Get-NextStart gives it; in the evening and night also
# 36 minutes after the last keyboard or mouse use, because a job may start
# after 30 (and the last check may be 5 minutes old when he presses
# Sleep). By day that second kind is left out: a PC he has just put to
# sleep does not switch itself on behind him. An alarm that would come
# less than 36 minutes after his last use is moved to that time, or the
# PC would wake, find itself "in use" and doze off again.
function Get-NextAlarm($Pending, $Limits) {
    $now = Get-Date
    $next = Get-NextStart $Pending $Limits
    $idle = Get-IdleMinutes
    if ($null -eq $idle) { return $next }
    # Not used for longer than that: a job that can start starts now.
    if ($idle -ge 36) { return $next }
    $free = $now.AddMinutes(36 - $idle)
    if ($null -ne $next -and $next -lt $free) { $next = $free }
    if (Test-Evening $free) {
        foreach ($job in $Pending) {
            $hours = if ($Limits.ContainsKey($job.Script)) { [double]$Limits[$job.Script] } else { 8 }
            if ($job.Script -eq "runner/jobs/hello.ps1" -or (Test-JobFits $job $hours $free)) {
                if ($null -eq $next -or $free -lt $next) { $next = $free }
                break
            }
        }
    }
    return $next
}

# Set (or with $null take back) the wake timer. The local log gets a line
# only when the time moves by more than half an hour: in the evening it
# moves along with every key pressed.
$script:AlarmAt = $null
$script:AlarmLogged = $null
function Set-NextAlarm($At) {
    if ($env:OS -ne "Windows_NT") { $script:AlarmAt = $At; return }
    try {
        Initialize-Sleeper
        if ($null -eq $At) {
            if ($null -ne $script:AlarmAt) { [TrinityRunner.Sleeper]::NoAlarm(); $script:AlarmAt = $null; $script:AlarmLogged = $null; Write-Log "Wake timer taken back: nothing is waiting for a later start" }
            return
        }
        $problem = [TrinityRunner.Sleeper]::WakeAt(([DateTime]$At).AddSeconds(30).ToUniversalTime().ToFileTimeUtc())
        $script:AlarmAt = $At
        if ($null -eq $script:AlarmLogged -or [Math]::Abs(($At - $script:AlarmLogged).TotalMinutes) -gt 30) {
            $script:AlarmLogged = $At
            Write-Log "Wake timer $(if ($problem) { "NOT set: $problem" } else { "set for $($At.ToString('ddd HH:mm', [Globalization.CultureInfo]::InvariantCulture))" }) (it stands however the PC goes to sleep)"
        }
    } catch { Write-Log "Wake timer: $($_.Exception.Message)" }
}

# Long jobs that cannot pause (calibrations, training) start only in the
# evening and night (advisor and owner, 31 October): in the day Ayman comes
# back to the PC, and Friday's 1.0.0 calibration was stopped three times
# and dropped. Daytime idle time goes to short jobs (test chunks, about an
# hour) and to resumable tuning.
function Test-Evening($At = $null) {
    $now = if ($null -ne $At) { [DateTime]$At } else { Get-Date }
    $e = [DateTime]::ParseExact($EveningStart, "HH:mm", $null)
    $d = [DateTime]::ParseExact($MorningDeadline, "HH:mm", $null)
    $start = $now.Date.AddHours($e.Hour).AddMinutes($e.Minute)
    $end = $now.Date.AddHours($d.Hour).AddMinutes($d.Minute)
    return ($now -ge $start -or $now -lt $end)
}

# The night as the sleep rules see it (from 9 pm). Between 7 and 9 pm long
# jobs may start, but the PC sleeps only by the day's stricter rules: Ayman
# may be watching something without touching the keyboard.
function Test-Night {
    $now = Get-Date
    $e = [DateTime]::ParseExact($NightStart, "HH:mm", $null)
    $d = [DateTime]::ParseExact($MorningDeadline, "HH:mm", $null)
    return ($now -ge $now.Date.AddHours($e.Hour).AddMinutes($e.Minute) -or $now -lt $now.Date.AddHours($d.Hour).AddMinutes($d.Minute))
}

function Get-FittedArgs($Job, [double]$LimitHours = 9) {
    if (Test-ResumableTraining $Job) {
        # Until the deadline, and within the job's own time limit.
        $left = [Math]::Floor(((Get-ResumableDeadline) - (Get-Date)).TotalMinutes) - 25   # builds, bench, publishing
        $left = [Math]::Min($left, [Math]::Floor($LimitHours * 60) - 30)
        return @(@($Job.Args | Where-Object { $_ -ne "-Minutes" }) + @("-Minutes", "$left"))
    }
    if ($Job.Args -notcontains "-Tune") { return $Job.Args }
    $left = [Math]::Floor(((Get-ResumableDeadline) - (Get-Date)).TotalMinutes) - 20   # build time and the last step
    $out = @(); $skip = $false; $minutes = $left
    for ($i = 0; $i -lt $Job.Args.Count; $i++) {
        if ($skip) { $skip = $false; continue }
        if ($Job.Args[$i] -eq "-Minutes" -and $i + 1 -lt $Job.Args.Count) {
            $minutes = [Math]::Min($left, [int]$Job.Args[$i + 1]); $skip = $true; continue
        }
        $out += $Job.Args[$i]
    }
    return @($out + @("-Minutes", "$minutes"))
}

# --- first start for this account: tools and git settings -----------------
function Initialize-Account {
    $creds = (Join-Path $RunnerDir "secret\git-credentials") -replace '\\', '/'
    # Only the stored key: an empty entry first switches off Git for Windows'
    # own credential manager, which would wait for a sign-in window nobody sees.
    & git config --global --unset-all credential.helper
    $empty = if ($PSVersionTable.PSVersion.Major -le 5) { '""' } else { "" }   # Windows PowerShell drops a bare empty argument
    & git config --global --add credential.helper $empty
    & git config --global --add credential.helper "store --file=$creds"
    & git config --global core.autocrlf true
    # The installer (an administrator) created the clone's folder, so git
    # would refuse to work in it without this.
    $safe = $Clone -replace '\\', '/'
    if (@(& git config --global --get-all safe.directory) -notcontains $safe) { & git config --global --add safe.directory $safe }
    $cargoBin = Join-Path $env:USERPROFILE ".cargo\bin"
    if (-not ($env:PATH -split ';' -contains $cargoBin)) { $env:PATH = "$cargoBin;$env:PATH" }
    if (-not (Test-Cargo)) {
        Write-Log "Installing Rust for this account (one time)"
        $init = Join-Path $StateDir "rustup-init.exe"
        Invoke-WebRequest -Uri "https://win.rustup.rs/x86_64" -OutFile $init -UseBasicParsing
        $old = $ErrorActionPreference
        $ErrorActionPreference = "Continue"     # rustup reports progress on stderr
        try { & $init -y --profile minimal --default-toolchain stable 2>&1 | Out-Null } finally { $ErrorActionPreference = $old }
        if (-not (Test-Cargo)) { throw "Rust could not be installed for $env:USERNAME." }
        Write-Log "Rust installed"
    }
}

# True if cargo runs (a half-finished install has cargo but no toolchain).
function Test-Cargo {
    if (-not (Get-Command cargo -ErrorAction SilentlyContinue)) { return $false }
    $old = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    try { & cargo --version 2>&1 | Out-Null; return ($LASTEXITCODE -eq 0) } finally { $ErrorActionPreference = $old }
}

# ES_CONTINUOUS, plus ES_SYSTEM_REQUIRED while a job runs.
function Set-Awake([bool]$On) {
    if (-not $script:CanHoldAwake) { return }
    $flags = if ($On) { [uint32]2147483649 } else { [uint32]2147483648 }
    [TrinityRunner.Power]::SetThreadExecutionState($flags) | Out-Null
}

# Sleep when the work is done (Ayman, 18 November and 30 November; CLAUDE.md
# runner rule 9), at any hour: when no queued job can start now (or the
# queue is empty), with no keyboard or mouse use for 30 minutes, no restart
# pending, no STOP switch and no other Trinity program running. Never
# during a job. At night (21:00-06:55, $NightStart) an unknown idle time (nobody signed
# in) also counts, as before. By day the idle time must be known, and the PC
# is left alone while another program asks Windows to stay awake (a video,
# a download, a presentation): that is Ayman using it without the keyboard.
# Before sleeping a wake timer is set for the next time a queued job could
# start (for example 19:00 for a long job); the installed 11 pm and 6 am
# timers stay. A job queued while the PC sleeps is seen at the next wake:
# that timer, 11 pm, 6 am, or when Ayman uses the PC. Wake timers stay
# allowed (SetSuspendState: no hibernate, wake events on). The runner's
# account must switch on its shutdown privilege first.
$script:JobSinceSleep = $false
$script:NothingFits = $false
$script:NextStart = $null
$script:EveningHold = $null   # set in every cycle (Get-EveningHold)
$script:WokeAt = $null; $script:WokeByHand = $false
$script:RestUntil = $null     # end of the rest after a long job
$script:RestFor = ""          # the job that starts after it
$script:StartedAt = Get-Date   # the runner starts when Windows starts
function Initialize-Sleeper {
    if ("TrinityRunner.Sleeper" -as [type]) { return }
    Add-Type -TypeDefinition @'
using System;
using System.Runtime.InteropServices;
namespace TrinityRunner {
    public static class Sleeper {
        [StructLayout(LayoutKind.Sequential, Pack = 1)]
        struct TokPriv1Luid { public int Count; public long Luid; public int Attr; }
        [DllImport("advapi32.dll", SetLastError = true)] static extern bool OpenProcessToken(IntPtr h, int access, out IntPtr token);
        [DllImport("advapi32.dll", SetLastError = true)] static extern bool LookupPrivilegeValue(string host, string name, out long luid);
        [DllImport("advapi32.dll", SetLastError = true)] static extern bool AdjustTokenPrivileges(IntPtr token, bool disableAll, ref TokPriv1Luid state, int len, IntPtr prev, IntPtr retLen);
        [DllImport("kernel32.dll")] static extern IntPtr GetCurrentProcess();
        [DllImport("powrprof.dll", SetLastError = true)] static extern bool SetSuspendState(bool hibernate, bool force, bool disableWakeEvent);
        [DllImport("kernel32.dll", SetLastError = true, CharSet = CharSet.Unicode)] static extern IntPtr CreateWaitableTimer(IntPtr attrs, bool manualReset, string name);
        [DllImport("kernel32.dll", SetLastError = true)] static extern bool SetWaitableTimer(IntPtr timer, ref long due, int period, IntPtr routine, IntPtr arg, bool resume);
        [DllImport("powrprof.dll")] static extern uint CallNtPowerInformation(int level, IntPtr inBuffer, uint inLength, out uint outBuffer, uint outLength);
        static IntPtr timer = IntPtr.Zero;
        // "" when the PC went to sleep (and has woken again), else what failed.
        public static string Sleep() {
            IntPtr token;
            if (!OpenProcessToken(GetCurrentProcess(), 0x0020 | 0x0008, out token)) return "OpenProcessToken error " + Marshal.GetLastWin32Error();
            TokPriv1Luid tp; tp.Count = 1; tp.Attr = 2; tp.Luid = 0;
            if (!LookupPrivilegeValue(null, "SeShutdownPrivilege", out tp.Luid)) return "LookupPrivilegeValue error " + Marshal.GetLastWin32Error();
            AdjustTokenPrivileges(token, false, ref tp, 0, IntPtr.Zero, IntPtr.Zero);
            int e = Marshal.GetLastWin32Error();
            if (e != 0) return "AdjustTokenPrivileges error " + e;
            if (!SetSuspendState(false, false, false)) return "SetSuspendState error " + Marshal.GetLastWin32Error();
            return "";
        }
        // Ask Windows to wake the PC at this time (a UTC file time). "" when set.
        public static string WakeAt(long fileTimeUtc) {
            if (timer == IntPtr.Zero) timer = CreateWaitableTimer(IntPtr.Zero, true, null);
            if (timer == IntPtr.Zero) return "CreateWaitableTimer error " + Marshal.GetLastWin32Error();
            if (!SetWaitableTimer(timer, ref fileTimeUtc, 0, IntPtr.Zero, IntPtr.Zero, true)) return "SetWaitableTimer error " + Marshal.GetLastWin32Error();
            if (Marshal.GetLastWin32Error() == 50) return "this PC cannot be woken by a timer";
            return "";
        }
        // Take the wake timer back.
        [DllImport("kernel32.dll", SetLastError = true)] static extern bool CancelWaitableTimer(IntPtr timer);
        public static void NoAlarm() { if (timer != IntPtr.Zero) CancelWaitableTimer(timer); }
        // Programs asking Windows to stay awake: 1 = the system, 2 = the
        // screen, 64 = away mode (added up); -1 when it cannot be read.
        public static int StayAwake() {
            uint state;
            if (CallNtPowerInformation(16, IntPtr.Zero, 0, out state, 4) != 0) return -1;
            return (int)(state & 0x43);
        }
    }
}
'@
}
# Is another program asking Windows to keep the PC or the screen on?
# "" when none; otherwise the reason not to sleep by day.
function Get-StayAwakeReason {
    try {
        Initialize-Sleeper
        $state = [TrinityRunner.Sleeper]::StayAwake()
    } catch { return "cannot tell whether another program needs the PC awake ($($_.Exception.Message))" }
    if ($state -lt 0) { return "cannot tell whether another program needs the PC awake" }
    if ($state -ne 0) { return "another program asks Windows to stay awake (for example a video or a download)" }
    return ""
}
function Test-SleepNow {
    if (-not $script:NothingFits -and -not $script:RestFor) { return $false }
    if (Test-Path -LiteralPath (Join-Path $RunnerDir "STOP")) { return $false }
    if ((Test-RestartPending) -or (Test-Busy)) { return $false }
    # Not for a few minutes: a job that can start within 10 minutes is waited for awake.
    # (The same for the last 10 minutes of a rest.)
    if ($script:NextStart -and ($script:NextStart - (Get-Date)).TotalMinutes -lt 10) { return $false }
    # Woken by somebody and not by the runner's own alarm: awake for 30
    # minutes, whatever the idle time says. Just after a wake it is still
    # the one from before the sleep (31 December 2026, 4:51 pm: back to
    # sleep while Ayman was sitting down at the PC).
    if ($script:WokeByHand -and $script:WokeAt -and ((Get-Date) - $script:WokeAt).TotalMinutes -lt 30) {
        Write-Note "Not sleeping yet: somebody woke the PC less than 30 minutes ago."
        return $false
    }
    $idle = Get-IdleMinutes
    if ($null -eq $idle) {
        # Idle time unknown (nobody signed in, or the beacon stopped). By day
        # that never counts as idle. At night it does, but not in the first
        # 30 minutes after the PC was switched on or woke: someone has just
        # pressed a button (1 December: asleep again at 6:52 am, two
        # minutes after Ayman switched the PC on).
        if (-not (Test-Night)) { return $false }
        $since = if ($script:WokeAt) { $script:WokeAt } else { $script:StartedAt }
        if ($since -and ((Get-Date) - $since).TotalMinutes -lt 30) {
            Write-Note "Not sleeping yet: the PC was switched on or woke less than 30 minutes ago and nobody has signed in."
            return $false
        }
        return $true
    }
    if (Test-Night) { return ($idle -ge 30) }
    if ($idle -lt 30) { return $false }
    $why = Get-StayAwakeReason
    if ($why) { Write-Note "Not sleeping by day: $why."; return $false }
    return $true
}
# The PC has just woken. By the runner's own alarm? Then that time has just
# come; any other wake counts as somebody at the PC.
function Set-Woke {
    $script:WokeAt = Get-Date
    $after = if ($script:AlarmAt) { ($script:WokeAt - $script:AlarmAt).TotalMinutes } else { -999 }
    $script:WokeByHand = $after -lt -1 -or $after -gt 5
}
function Invoke-Sleep {
    $night = Test-Night
    $entered = Get-Date
    $what = if ($script:RestFor) { "resting after a long job; $($script:RestFor) starts after it" } elseif ($night) { "the night's work is done; no queued job fits before $MorningDeadline" } else { "nothing queued can start now" }
    $wake = ""
    try {
        Initialize-Sleeper
        if ($script:NextStart) {
            # Half a minute late, so the check after waking falls inside the start time.
            $problem = [TrinityRunner.Sleeper]::WakeAt($script:NextStart.AddSeconds(30).ToUniversalTime().ToFileTimeUtc())
            $when = if ($script:NextStart.Date -eq (Get-Date).Date) { $script:NextStart.ToString("HH:mm") } else { $script:NextStart.ToString("ddd HH:mm", [Globalization.CultureInfo]::InvariantCulture) }
            if (-not $problem) { $script:AlarmAt = $script:NextStart }
            $wake = if ($problem) { "; wake timer for $when NOT set: $problem" } else { "; wake timer set for $when" }
        }
        Write-Log "SLEEP: $what$wake; putting the PC to sleep"
        # The public log gets the sleep when it belongs to the jobs (at night,
        # after a job, or with a job waiting), not every time the PC idles by day.
        if ($night -or $script:JobSinceSleep -or $script:NextStart) { Publish-Log "SLEEP ($what$wake)" }
        $script:JobSinceSleep = $false
        # 28 December 2026: Windows dozed off by itself while the line above
        # was being published; when Ayman woke the PC at 9:43 am the runner
        # went on from here and put it straight back to sleep. A clock that
        # has jumped means the PC slept and was woken: look at everything again.
        if (((Get-Date) - $entered).TotalMinutes -gt 3) {
            Set-Woke
            Write-Log "Not sleeping: the PC slept and woke in the meantime (since $($entered.ToString('HH:mm')))"
            return
        }
        $asleep = Get-Date
        $problem = [TrinityRunner.Sleeper]::Sleep()
        if ($problem) { Write-Log "SLEEP failed: $problem (the PC stays awake)"; Publish-Log "SLEEP failed: $problem"; return }
        # Windows comes back here after the PC has woken: look at the queue at
        # once, before it dozes off again (it does so about 2 minutes after a
        # timer woke it).
        if (((Get-Date) - $asleep).TotalMinutes -gt 2) {
            Set-Woke
            Write-Log "The PC woke from sleep (asleep since about $($asleep.ToString('HH:mm')))"
        }
    } catch { Write-Log "SLEEP failed: $($_.Exception.Message)" }
}

# Any error that would stop the runner is written to the log first.
trap { Write-Log "Runner stopped by an error: $($_.Exception.Message)"; break }
Write-Log "Runner started on '$Machine' as $env:USERNAME"
# The runner puts the PC to sleep when it has nothing to do (Test-SleepNow);
# it is kept awake only while a job runs (Set-Awake). Windows wake timers
# wake it to check the queue: the installed task "Trinity Runner Wake" at
# 11 pm and 6 am, and the runner's own timer for the next possible start.
$script:CanHoldAwake = $false
if ($env:OS -eq "Windows_NT") {
    try {
        Add-Type -Namespace TrinityRunner -Name Power -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint esFlags);'
        $script:CanHoldAwake = $true
    } catch { Write-Log "Cannot hold the PC awake during jobs: $($_.Exception.Message)" }
}
try { Initialize-Account } catch { Write-Log "Setup problem: $($_.Exception.Message)" }
# A job that was running when the machine went down is not restarted by
# itself; it is reported, and the Session decides whether to queue it again.
$status = Get-JobStatus
foreach ($id in @($status.Keys)) {
    if ($status[$id] -eq "STARTED") {
        Set-JobStatus $id "INTERRUPTED"
        Write-Log "INTERRUPTED $id (the runner stopped while it ran)"
        Publish-Log "INTERRUPTED $id (the runner stopped while it ran)"
    }
}
# One published line whenever the runner starts (Session, 23 December 2026):
# which runner.ps1 is installed, taken from the installer's version.txt
# (the commit only). A reinstall then shows in trinity-results by itself,
# and nobody has to send a screenshot of it (CLAUDE.md, No relay).
try {
    $installed = ""
    $versionFile = Join-Path $RunnerDir "version.txt"
    if (Test-Path -LiteralPath $versionFile) {
        $text = Get-Content -LiteralPath $versionFile -Raw
        $found = [regex]::Match($text, 'runner\.ps1 last changed in ([0-9a-f]{7,40})')
        if ($found.Success) { $installed = $found.Groups[1].Value }
        # Also the commit the installer itself was run from (24 December
        # 2026): a reinstall for a change in the installer alone, such as
        # a Windows setting, then shows in the log too.
        $from = [regex]::Match($text, 'at commit ([0-9a-f]{7,40})')
        if ($found.Success -and $from.Success) { $installed = "$installed; installed from commit $($from.Groups[1].Value)" }
    }
    $what = if ($installed) { "runner.ps1 of commit $installed" } else { "installed version not known" }
    Write-Log "RUNNER UP ($what)"
    Publish-Log "RUNNER UP ($what)"
} catch { Write-Log "Could not publish the start line: $($_.Exception.Message)" }
while ($true) {
    $ran = $false
    try { $ran = Invoke-Cycle } catch { Write-Log "Cycle error: $($_.Exception.Message)" }
    if (-not $ran) { Set-Awake $false }   # nothing running: Windows may let the PC sleep
    $before = Get-Date
    if (-not $ran -and (Test-SleepNow)) { Invoke-Sleep }
    if ($Once) { break }
    if ($script:WokeAt -and $script:WokeAt -gt $before) { continue }
    # Wait by the wall clock in short steps, so a check follows soon after
    # the PC wakes (Windows puts it back to sleep a few minutes after a timer wake).
    $due = (Get-Date).AddSeconds($(if ($ran) { 30 } else { $PollSeconds }))
    # A rest spent awake (another program needs the PC) ends on time.
    if (-not $ran -and $script:RestFor -and $script:RestUntil -lt $due) { $due = $script:RestUntil.AddSeconds(5) }
    $tick = Get-Date
    while ((Get-Date) -lt $due) {
        Start-Sleep -Seconds 15
        $now = Get-Date
        if (($now - $tick).TotalSeconds -gt 120) { Set-Woke; Write-Log "The PC woke from sleep (asleep since about $($tick.ToString('HH:mm')))"; break }
        $tick = $now
    }
}
