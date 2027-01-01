# Calibration: estimate Trinity's real CCRL rating.
#
# Self-play tests (SPRT) only say "better or worse than the last version".
# To know where Trinity stands on the CCRL list, it plays matches against
# engines that have a known CCRL rating. Double-click 5-Calibrate.bat.
#
# The opponents are built from their authors' public source code at the
# exact version that CCRL rated, so no download links can go stale.

param(
    [string]$Ref = "main",        # Trinity version to measure
    [int]$Rounds = 500,           # per opponent; each round is 2 games (both colours)
    [string]$TC = "10+0.1",
    [int]$Hash = 16,
    [int]$Concurrency = 0,        # 0 = automatic (14 on the main PC)
    # Processors the games may use, as a hex mask (for example 0xFF0 = logical
    # processors 4-11, the 8 efficiency cores of the laptop's i7-1355U), so
    # games never mix fast and slow cores. Empty = all.
    [string]$Affinity = "",
    [switch]$NoUpdate,
    # One-off match instead of calibration: the name of an unrated opponent
    # whose Windows build is saved as sprt\opponents\<name>.exe.
    [string]$Vs = "",
    # Measuring how we measure (Ayman, 27 December 2026; plan: the referee):
    # -Engine <name> puts another program in Trinity's place, and -Opponents
    # new plays the second set of five. Programs of others are only run,
    # from sprt\opponents\<name>.exe or, with their data files beside them,
    # from the folder sprt\opponents\<name>.
    [string]$Engine = "",
    [ValidateSet("usual", "new")][string]$Opponents = "usual",
    # Re-tuning instead of calibration (docs/spsa-runner-design.md): one
    # SPSA chain (A or B) against the same rated opponents, for -Minutes.
    [switch]$Tune,
    [ValidateSet("A", "B", "C", "D")][string]$Chain = "A",
    [int]$Minutes = 270,
    # Threads for Trinity and for the opponents (the 4-core measurement:
    # advisor's note of 14 December 2026, on Ayman's "Yes, measure it").
    # With either above 1: an engine on N threads gets N times -Hash (CCRL
    # allows its 4CPU engines up to four times the hash); the games played
    # at once are limited so that the thinking engines together never use
    # more than the processor's real cores; and the result and the game
    # files are named "<ref>-t<N>v<M>", so they are never taken for a
    # normal calibration. With both at 1 nothing changes.
    [ValidateRange(1, 16)][int]$Threads = 1,
    [ValidateRange(1, 16)][int]$OppThreads = 1,
    # The same openings for two runs (Ayman, 23 December 2026, "Yes to all
    # four"; Scout's idea of 18 October). Without either option the openings
    # are drawn by chance for every run, as before. Two runs that play the
    # same openings in the same order against each opponent share that part
    # of the luck, so the difference between two builds is read more
    # narrowly.
    # -SameOpenings: the openings follow from the date of the sitting. The
    #   "day" changes at 7:15 am, when no job runs, so the two runs of a
    #   pair, by night or by day, get the same openings, and every sitting
    #   gets other ones.
    # -Seed N: the openings follow from the number N (GitHub's machines:
    #   each machine its own number, the same for both builds).
    [switch]$SameOpenings,
    [ValidateRange(0, 999999999)][long]$Seed = 0,
    # Do not stop a game as drawn because both engines print a nearly level
    # score (Ayman, 30 December 2026, the test of contempt at 30; the
    # referee's change): contempt moves the printed scores, so the rule would
    # stop the two builds' games differently. Games end by the rules of chess
    # or by the win/loss stop. Without this option nothing changes.
    [switch]$NoDrawStop,
    # Leave the summary and the games in sprt\results and publish nothing
    # (GitHub's own machines collect them there).
    [switch]$NoPublish
)

. (Join-Path $PSScriptRoot "common.ps1")
. (Join-Path $PSScriptRoot "tune-opponents.ps1")

# CCRL 40/15 ratings (single CPU), list of 9 October 2026.
$opponentList = @(
    @{ Name = "akimbo"; Version = "1.0.0"; Rating = 3474; Url = "https://github.com/jw1912/akimbo";
        Tag = "v1.0.0"; Binary = "akimbo"; CargoArgs = @(); Env = @{ EVALFILE = "resources/net.bin" } },
    # Downloaded by hand (Windows release builds): see GUIDE.md.
    @{ Name = "Patricia"; Version = "5.1"; Rating = 3488; Download = $true },
    @{ Name = "Bread"; Version = "4.0.0"; Rating = 3522; Download = $true },
    @{ Name = "Prune"; Version = "4.0.1"; Rating = 3543; Download = $true },
    # Added 23 November (Ayman): the first opponent above main, CCRL 40/15
    # 1 CPU, list of 21 November. Windows build hobbes-windows-avx2.exe from
    # the Hobbes 4.0 release, saved as Hobbes.exe.
    @{ Name = "Hobbes"; Version = "4.0"; Rating = 3612; Download = $true }
)
# The second set, chosen by a rule before any game (scout/2026-12-27-2.md,
# section 5; ratings: CCRL 40/15, one core, list of 24 December 2026).
if ($Opponents -eq "new") {
    $opponentList = @(
        @{ Name = "SlowChess-2.8"; Version = "Blitz 2.8"; Rating = 3471; Download = $true },
        @{ Name = "Seer-2.6"; Version = "2.6.0"; Rating = 3487; Download = $true },
        @{ Name = "rofChade-3.1"; Version = "3.1"; Rating = 3524; Download = $true },
        @{ Name = "RubiChess-20240112"; Version = "20240112"; Rating = 3561; Download = $true },
        @{ Name = "Alexandria-9.1.0"; Version = "9.1.0"; Rating = 3606; Download = $true }
    )
}
if ($Vs) { $opponentList = @(@{ Name = $Vs; Version = ""; Rating = $null; Download = $true }) }
# The goal line: #100 on the same list (Houdini 6, 4 CPUs).
$top100 = 3455

# Asks an engine (UCI) whether it has a given option. $true or $false; $null
# if the engine could not be asked. Used for threaded runs only: an
# opponent without a Threads option would silently play on one thread.
function Test-EngineOption([string]$Exe, [string]$OptionName) {
    $proc = $null
    try {
        $psi = New-Object Diagnostics.ProcessStartInfo
        $psi.FileName = $Exe
        $psi.WorkingDirectory = (Split-Path $Exe -Parent)
        $psi.UseShellExecute = $false
        $psi.RedirectStandardInput = $true
        $psi.RedirectStandardOutput = $true
        $psi.CreateNoWindow = $true
        $proc = [Diagnostics.Process]::Start($psi)
        $proc.StandardInput.WriteLine("uci")
        $proc.StandardInput.Flush()
        # Read the answer line by line until "uciok" (at most 15 seconds),
        # and only then say "quit". Until 17 December 2026 "quit" was sent
        # at once and the whole output awaited, so an engine that is slow
        # to leave counted as "could not be asked" (Prune, 16 December).
        $deadline = [DateTime]::UtcNow.AddSeconds(15)
        $seen = New-Object Text.StringBuilder
        $ok = $false
        while ($true) {
            $left = [int]($deadline - [DateTime]::UtcNow).TotalMilliseconds
            if ($left -le 0) { break }
            $task = $proc.StandardOutput.ReadLineAsync()
            if (-not $task.Wait($left)) { break }
            $line = $task.Result
            if ($null -eq $line) { break }
            [void]$seen.AppendLine($line)
            if ($line -match '^\s*uciok\b') { $ok = $true; break }
        }
        try { $proc.StandardInput.WriteLine("quit"); $proc.StandardInput.Close() } catch { }
        try { if (-not $proc.WaitForExit(3000)) { $proc.Kill() } } catch { }
        if (-not $ok) { return $null }
        return [bool]($seen.ToString() -match "(?im)^\s*option\s+name\s+$([regex]::Escape($OptionName))\s+type\b")
    } catch {
        if ($proc) { try { $proc.Kill() } catch { } }
        return $null
    }
}

# How many processor cores an engine keeps busy when it is told to use
# $ThreadCount threads: the engine is started alone, thinks from the start
# position for 4 seconds, and the processor time it used in that time is
# divided by the time that passed. About 4 for an engine that really
# searches on 4 threads, about 1 for one that ignores the option. $null
# if it could not be measured. Used for threaded runs only (referee's
# verdict of 17 December 2026: see an engine use its threads, do not
# take the option's name for it).
function Measure-EngineCores([string]$Exe, [int]$ThreadCount) {
    $proc = $null
    try {
        $psi = New-Object Diagnostics.ProcessStartInfo
        $psi.FileName = $Exe
        $psi.WorkingDirectory = (Split-Path $Exe -Parent)
        $psi.UseShellExecute = $false
        $psi.RedirectStandardInput = $true
        $psi.RedirectStandardOutput = $true
        $psi.CreateNoWindow = $true
        $proc = [Diagnostics.Process]::Start($psi)
        # One read is kept open at a time; a read that ran out of time is
        # asked again for the same line, never started twice.
        $state = @{ Pending = $null }
        $waitFor = {
            param([string]$Pattern, [int]$Seconds)
            $deadline = [DateTime]::UtcNow.AddSeconds($Seconds)
            while ($true) {
                $left = [int]($deadline - [DateTime]::UtcNow).TotalMilliseconds
                if ($left -le 0) { return $false }
                if ($null -eq $state.Pending) { $state.Pending = $proc.StandardOutput.ReadLineAsync() }
                if (-not $state.Pending.Wait($left)) { return $false }
                $line = $state.Pending.Result
                $state.Pending = $null
                if ($null -eq $line) { return $false }
                if ($line -match $Pattern) { return $true }
            }
        }
        $send = { param([string]$Text) $proc.StandardInput.WriteLine($Text); $proc.StandardInput.Flush() }
        & $send "uci"
        if (-not (& $waitFor '^\s*uciok\b' 15)) { throw "no uciok" }
        & $send "setoption name Threads value $ThreadCount"
        & $send "setoption name Hash value 64"
        & $send "isready"
        if (-not (& $waitFor '^\s*readyok\b' 30)) { throw "no readyok" }
        & $send "ucinewgame"
        & $send "position startpos"
        & $send "isready"
        if (-not (& $waitFor '^\s*readyok\b' 30)) { throw "no readyok" }
        $proc.Refresh()
        $cpuBefore = $proc.TotalProcessorTime
        $clock = [Diagnostics.Stopwatch]::StartNew()
        & $send "go movetime 4000"
        if (-not (& $waitFor '^\s*bestmove\b' 20)) { throw "no bestmove" }
        $clock.Stop()
        $proc.Refresh()
        $cpuUsed = ($proc.TotalProcessorTime - $cpuBefore).TotalSeconds
        try { & $send "quit"; $proc.StandardInput.Close() } catch { }
        try { if (-not $proc.WaitForExit(3000)) { $proc.Kill() } } catch { }
        if ($clock.Elapsed.TotalSeconds -lt 1) { return $null }
        $coresBusy = [double]($cpuUsed / $clock.Elapsed.TotalSeconds)
        # A thinking engine keeps at least one core busy. Far less means the
        # program started here only launched the engine (a wrapper), so
        # nothing was measured.
        if ($coresBusy -lt 0.5) { return $null }
        return $coresBusy
    } catch {
        if ($proc) { try { $proc.Kill() } catch { } }
        return $null
    }
}

# Seconds each player spent thinking in a game file, by name, summed over
# all its games: the time the match program wrote after each move. Book
# moves carry no time. Used with the processor time gathered during a
# threaded match (see the sampler in the match loop).
function Get-ThinkingSeconds([string]$PgnPath) {
    $total = @{}
    $inv = [Globalization.CultureInfo]::InvariantCulture
    $text = Get-Content -LiteralPath $PgnPath -Raw
    foreach ($game in ([regex]::Split("$text", '(?m)^(?=\[Event )'))) {
        if ($game -notmatch '\[White "([^"]*)"\]') { continue }
        $white = $Matches[1]
        if ($game -notmatch '\[Black "([^"]*)"\]') { continue }
        $black = $Matches[1]
        $body = (($game -split "\r?\n") | Where-Object { $_ -notmatch '^\s*\[' }) -join " "
        $nextIsWhite = $true
        $lastMover = ""
        foreach ($m in [regex]::Matches($body, '\{[^}]*\}|\d+\.\.\.|\d+\.|[^\s{}]+')) {
            $tok = $m.Value
            if ($tok.StartsWith("{")) {
                if ($lastMover -and $tok -match '/\d+\s+([0-9]+(?:\.[0-9]+)?)s') {
                    $total[$lastMover] = [double]$total[$lastMover] + [double]::Parse($Matches[1], $inv)
                }
            } elseif ($tok -match '^\d+\.\.\.$') { $nextIsWhite = $false
            } elseif ($tok -match '^\d+\.$') { $nextIsWhite = $true
            } elseif ($tok -match '^(1-0|0-1|1/2-1/2|\*)$') { $lastMover = ""
            } else {
                $lastMover = if ($nextIsWhite) { $white } else { $black }
                $nextIsWhite = -not $nextIsWhite
            }
        }
    }
    return $total
}

# Trinity's result in every game of a match, by round: for each round two
# letters, her game as White and then her game as Black (W win, D draw,
# L loss, - not played). Printed only for runs on fixed openings, so that
# two runs on the same openings can be compared game by game.
function Get-RoundResults([string]$PgnPath) {
    $byRound = @{}
    $text = Get-Content -LiteralPath $PgnPath -Raw
    foreach ($game in ("$text" -split '(?m)^(?=\[Event )')) {
        if ($game -notmatch '\[Result "([^"]+)"\]') { continue }
        $result = $Matches[1]
        if ($game -notmatch '\[Round "(\d+)') { continue }
        $round = [int]$Matches[1]
        $white = $game -match '\[White "Trinity"\]'
        $letter = "-"
        if ($result -eq "1/2-1/2") { $letter = "D" }
        elseif ($result -eq "1-0") { $letter = if ($white) { "W" } else { "L" } }
        elseif ($result -eq "0-1") { $letter = if ($white) { "L" } else { "W" } }
        if (-not $byRound.ContainsKey($round)) { $byRound[$round] = @("-", "-") }
        $slot = if ($white) { 0 } else { 1 }
        $byRound[$round][$slot] = $letter
    }
    return (@($byRound.Keys | Sort-Object | ForEach-Object { "$($byRound[$_][0])$($byRound[$_][1])" }) -join " ")
}

# A ready-made program: <folder>\<name>.exe, or the one program in the
# folder <folder>\<name>; $null if there is none.
function Find-Program([string]$Folder, [string]$Name) {
    $file = Join-Path $Folder "$Name.exe"
    if (Test-Path -LiteralPath $file) { return $file }
    $own = Join-Path $Folder $Name
    if (-not (Test-Path -LiteralPath $own)) { return $null }
    $found = @(Get-ChildItem -LiteralPath $own -File -Filter *.exe)
    if ($found.Count -ne 1) { Stop-WithMessage "$own holds $($found.Count) programs; exactly one is expected." }
    return $found[0].FullName
}

function Build-Opponent($Opp) {
    $dir = Join-Path $script:Work "opponents"
    New-Item -ItemType Directory -Force -Path $dir | Out-Null
    $oppExe = Join-Path $dir "$($Opp.Name)-$($Opp.Version)$($script:ExeSuffix)"
    if (Test-Path $oppExe) { return $oppExe }

    Write-Step "Building opponent $($Opp.Name) $($Opp.Version) from its source code"
    $src = Join-Path $dir "src-$($Opp.Name)"
    if (Test-Path $src) { Remove-Item -Recurse -Force $src }
    Invoke-Native git @("clone", "--quiet", "--depth", "1", "--branch", $Opp.Tag, $Opp.Url, $src)
    $saved = @{}
    $vars = @{ RUSTFLAGS = "-C target-cpu=native" } + $Opp.Env
    foreach ($k in $vars.Keys) {
        $saved[$k] = [Environment]::GetEnvironmentVariable($k)
        [Environment]::SetEnvironmentVariable($k, $vars[$k])
    }
    try {
        $target = Join-Path $dir "target-$($Opp.Name)"
        Invoke-Native cargo (@("build", "--release", "--manifest-path", (Join-Path $src "Cargo.toml"),
                "--target-dir", $target) + $Opp.CargoArgs)
    } finally {
        foreach ($k in $saved.Keys) { [Environment]::SetEnvironmentVariable($k, $saved[$k]) }
    }
    $output = Join-Path (Join-Path $target "release") "$($Opp.Binary)$($script:ExeSuffix)"
    if (-not (Test-Path $output)) { Stop-WithMessage "Building $($Opp.Name) did not produce $output." }
    Copy-Item $output $oppExe -Force
    Remove-Item -Recurse -Force $src
    return $oppExe
}

# Trinity's lost games from fastchess PGN files, as one PGN text.
function Get-LostGames($PgnFiles) {
    $lost = New-Object System.Text.StringBuilder
    $count = 0
    foreach ($pair in $PgnFiles) {
        $file = $pair[1]
        if (-not (Test-Path -LiteralPath $file)) { continue }
        $text = Get-Content -LiteralPath $file -Raw
        foreach ($game in ($text -split '(?m)^(?=\[Event )')) {
            if ($game -notmatch '\[Result "([^"]+)"\]') { continue }
            $result = $Matches[1]
            $white = $game -match '\[White "Trinity"\]'
            $black = $game -match '\[Black "Trinity"\]'
            if (($white -and $result -eq "0-1") -or ($black -and $result -eq "1-0")) {
                [void]$lost.Append($game.TrimEnd()).Append("`n`n")
                $count++
            }
        }
    }
    return @($lost.ToString(), $count)
}

function Publish-CalibrationRecord($Stamp, $Ref, $SummaryText, $PgnFiles) {
    $lost = Get-LostGames $PgnFiles
    $safeRef = $Ref -replace '[^A-Za-z0-9._-]', '_'
    if ($env:TRINITY_RESULTS_DIR) {
        Publish-ToResultsRepo "Calibration of '$Ref' ($Stamp): summary and Trinity's $($lost[1]) lost games" @{
            "test-results/calibration-$Stamp-$safeRef.txt" = $SummaryText
            "games/calibration-$Stamp-$safeRef-losses.pgn" = $lost[0]
        }
        return
    }
    $tree = Join-Path $script:Work "publish-calibration"
    if (Test-Path $tree) { Invoke-Native git @("-C", $script:Root, "worktree", "remove", "--force", $tree) }
    Invoke-Native git @("-C", $script:Root, "worktree", "prune")
    Invoke-Native git @("-C", $script:Root, "fetch", "origin", "main")
    Invoke-Native git @("-C", $script:Root, "worktree", "add", "--detach", $tree, "origin/main")
    try {
        $resultsDir = Join-Path $tree "test-results"
        $gamesDir = Join-Path $tree "games"
        New-Item -ItemType Directory -Force -Path $resultsDir, $gamesDir | Out-Null
        Set-Content -Path (Join-Path $resultsDir "calibration-$Stamp-$safeRef.txt") -Value $SummaryText
        $gamesFile = Join-Path $gamesDir "calibration-$Stamp-$safeRef-losses.pgn"
        [IO.File]::WriteAllText($gamesFile, $lost[0])
        Invoke-Native git @("-C", $tree, "add", "test-results", "games")
        Invoke-Native git ($script:CommitIdentity + @("-C", $tree, "commit", "-m",
                "Calibration of '$Ref' ($Stamp): summary and Trinity's $($lost[1]) lost games"))
        Invoke-Native git @("-C", $tree, "push", "origin", "HEAD:main")
        Write-Good "Saved on GitHub: test-results\calibration-$Stamp-$safeRef.txt and $($lost[1]) lost games in games\."
    } finally {
        Invoke-Native git @("-C", $script:Root, "worktree", "remove", "--force", $tree)
    }
}

$keepAwake = $null
try {
    Assert-Tools
    Invoke-Housekeeping
    if (-not $NoUpdate) { Update-Repository }

    $running = @(Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.ProcessName -like "trinity*" })
    if ($running.Count -gt 0) {
        Write-Warn "Another Trinity job is still running (data generation or a test)."
        Write-Warn "Running both at once makes both slower and this measurement less accurate."
        Read-Host "Press Enter to continue anyway, or close this window to wait"
    }

    if ($Engine) {
        if ($Tune -or $Threads -gt 1 -or $OppThreads -gt 1) { Stop-WithMessage "-Engine is for plain matches on one thread only." }
        if ($Engine -notmatch '^[A-Za-z0-9._-]+$') { Stop-WithMessage "Not a valid program name: $Engine" }
        $Ref = $Engine
        $NoPublish = $true
    }
    $trinity = if ($Engine) { Find-Program (Join-Path $script:Work "opponents") $Engine } elseif ($Tune) { Build-Trinity "origin/$Ref" -Features "tune" } else { Build-Trinity "origin/$Ref" }
    if (-not $trinity) { Stop-WithMessage "There is no program called $Engine in sprt\opponents." }
    # Another program has no bench of ours: the start of its fingerprint.
    $bench = if ($Engine) { (Get-FileHash -Algorithm SHA256 -LiteralPath $trinity).Hash.Substring(0, 12) } else { Get-BenchNodes $trinity }
    $built = @()
    $opponentDir = Join-Path $script:Work "opponents"
    foreach ($o in $opponentList) {
        if ($o.Download) {
            $file = Find-Program $opponentDir $o.Name
            if ($file) {
                $built += , @($o, $file)
            } else {
                Write-Warn "Skipping $($o.Name) $($o.Version): save its Windows .exe as $(Join-Path $opponentDir "$($o.Name).exe") to include it."
            }
        } else {
            $built += , @($o, (Build-Opponent $o))
        }
    }

    if ($Concurrency -le 0) { $Concurrency = Get-DefaultConcurrency }
    $threaded = ($Threads -gt 1 -or $OppThreads -gt 1)
    $runLabel = $Ref
    if ($threaded) {
        if ($Tune) { Stop-WithMessage "-Threads and -OppThreads are for calibration matches, not for -Tune." }
        if ($Affinity) { Stop-WithMessage "-Threads and -OppThreads cannot be combined with -Affinity." }
        # Only the side to move thinks, so one game uses at most the larger
        # of the two thread counts; all games together stay within the
        # processor's real cores.
        $realCores = $null
        try {
            $realCores = (Get-CimInstance Win32_Processor -ErrorAction Stop | Measure-Object -Property NumberOfCores -Sum).Sum
        } catch { }
        if (-not $realCores) { $realCores = [Math]::Max(1, [int]([Environment]::ProcessorCount / 2)) }
        $gamesLimit = [Math]::Max(1, [int][Math]::Floor($realCores / [Math]::Max($Threads, $OppThreads)))
        if ($Concurrency -gt $gamesLimit) { $Concurrency = $gamesLimit }
        $runLabel = "$Ref-t${Threads}v${OppThreads}"
        Write-Host "Trinity on $Threads thread(s), opponents on $OppThreads thread(s): $Concurrency game(s) at a time on $realCores real cores."
    }
    if ($Affinity) {
        # Programs started from here (fastchess and the engines) inherit it.
        $mask = [Convert]::ToInt64(($Affinity -replace '^0x', ''), 16)
        [Diagnostics.Process]::GetCurrentProcess().ProcessorAffinity = [IntPtr]$mask
        Write-Host "Games run only on the processors of mask $Affinity."
    }
    $fastchess = Get-Fastchess
    # A balanced book, closer to how rating lists start their games than the
    # unbalanced book used for SPRT.
    $book = Get-OpeningBook "8moves_v3.pgn"
    # Endgame tablebases for every engine, as CCRL does, if present.
    $syzygy = Join-Path $script:Root "syzygy"
    $syzygyArg = if (Test-Path -LiteralPath $syzygy) { "option.SyzygyPath=$syzygy" } else { "option.Hash=$Hash" }
    if (Test-Path -LiteralPath $syzygy) { Write-Host "Using Syzygy tablebases from $syzygy for all engines." }
    if ($Tune) {
        $keepAwake = Start-KeepAwake
        $sha = Get-NativeOutput git @("-C", $script:Root, "rev-parse", "origin/$Ref")
        $opps = @($built | ForEach-Object { @{ Name = $_[0].Name; Exe = $_[1] } })
        Invoke-OpponentTune -Engine $trinity -Sha "$sha".Trim() -Ref $Ref -Opponents $opps -Fastchess $fastchess `
            -Book $book -TC $TC -SyzygyArg $syzygyArg -Concurrency $Concurrency -Chain $Chain -Minutes $Minutes
        return
    }
    $results = Join-Path $script:Work "results"
    New-Item -ItemType Directory -Force -Path $results | Out-Null
    $stamp = Get-Date -Format "yyyy-MM-dd_HH-mm"
    # The number the openings follow from (0 = drawn by chance).
    $openingSeed = $Seed
    if ($openingSeed -le 0 -and $SameOpenings) {
        $openingSeed = [long](Get-Date).AddMinutes(-435).ToString("yyyyMMdd")
    }

    # "depth=1" in place of a clock: every move is searched that deep (the lab,
    # docs/the-lab.md; GitHub's machines only, never a rating).
    $limit = if ($TC -match '^depth=\d+$') { $TC } else { "tc=$TC" }
    Write-Step "Calibration of '$Ref' ($($built.Count) opponents x $(2 * $Rounds) games, $TC, $Concurrency games at a time)"
    Write-Host "This takes about 30 minutes per opponent. To stop early, press Ctrl+C."
    $keepAwake = Start-KeepAwake
    $started = Get-Date

    $lines = @()
    if ($threaded -and $Threads -gt 1) {
        $busy = Measure-EngineCores $trinity $Threads
        $lines += if ($null -eq $busy) { "Processor use: Trinity could not be measured" } else {
            "Processor use: Trinity kept $($busy.ToString('0.0', [Globalization.CultureInfo]::InvariantCulture)) cores busy when started alone with Threads=$Threads"
        }
    }
    if ($Engine) { $lines += "Program under test: $Engine, in Trinity's place (called Trinity below; the number after its name is the start of its fingerprint, not a bench)" }
    if ($openingSeed -gt 0) {
        $lines += "Openings: number $openingSeed (every run with this number plays the same openings in the same order against each opponent)"
    }
    $pgnFiles = @()
    $sumW = 0.0; $sumWR = 0.0
    $oppIndex = 0
    foreach ($pair in $built) {
        $o = $pair[0]; $oppExe = $pair[1]
        $oppIndex++
        $name = "${stamp}_calibration_$($runLabel -replace '[^A-Za-z0-9._-]', '_')_vs_$($o.Name)"
        $log = Join-Path $results "$name.log"
        $pgn = Join-Path $results "$name.pgn"
        $pgnFiles += , @($o.Name, $pgn)
            # RawScore: since 10 December 2026 Trinity shows a corrected (lower) score in endings by default; our own matches ask for the score she plays by, so games are stopped as they always were and the game files keep that number. A version without the option only prints a warning.
        $oppNote = ""
        $coresNote = ""
        if ($threaded) {
            # An opponent that has no Threads option plays on one thread; say so.
            $oppThreadsHere = $OppThreads
            $oppEngine = @("-engine", "cmd=$oppExe", "name=$($o.Name)")
            if ($OppThreads -gt 1) {
                $hasThreads = Test-EngineOption $oppExe "Threads"
                if ($hasThreads -eq $false) {
                    $oppThreadsHere = 1
                    $oppNote = "$($o.Name) has no Threads option: it played on 1 thread"
                } elseif ($null -eq $hasThreads) {
                    $oppNote = "$($o.Name) could not be asked whether it has a Threads option"
                }
            }
            if ($oppThreadsHere -gt 1 -or $OppThreads -eq 1) { $oppEngine += "option.Threads=$oppThreadsHere" }
            $coresNote = ""
            if ($oppThreadsHere -gt 1) {
                $busy = Measure-EngineCores $oppExe $oppThreadsHere
                $coresNote = if ($null -eq $busy) { "Processor use: $($o.Name) could not be measured" } else {
                    "Processor use: $($o.Name) kept $($busy.ToString('0.0', [Globalization.CultureInfo]::InvariantCulture)) cores busy when started alone with Threads=$oppThreadsHere"
                }
            }
            $oppEngine += "option.Hash=$($Hash * $oppThreadsHere)"
            $fcHead = @(
                "-engine", "cmd=$trinity", "name=Trinity", "option.RawScore=true", "option.Threads=$Threads", "option.Hash=$($Hash * $Threads)"
            ) + $oppEngine + @("-each", "proto=uci", "tc=$TC")
            if (Test-Path -LiteralPath $syzygy) { $fcHead += $syzygyArg }
        } else {
            # A program with data files beside it is started in its own folder.
            # With -Engine the program under test is still called "Trinity" in
            # the match, because everything that counts the games looks for it.
            $own = @("-engine", "cmd=$trinity", "name=Trinity") + $(if ($Engine) { @("dir=$(Split-Path -Parent $trinity)") } else { @("option.RawScore=true") })
            $other = @("-engine", "cmd=$oppExe", "name=$($o.Name)")
            if ((Split-Path -Leaf (Split-Path -Parent $oppExe)) -eq $o.Name) { $other += "dir=$(Split-Path -Parent $oppExe)" }
            # SlowChess has its own opening book, on unless switched off.
            if ($Engine -like "SlowChess*") { $own += "option.OwnBook=false" }
            if ($o.Name -like "SlowChess*") { $other += "option.OwnBook=false" }
            $fcHead = $own + $other + @(
                "-each", "proto=uci", $limit, "option.Hash=$Hash", "option.Threads=1",
                $syzygyArg
            )
        }
        $fcArgs = $fcHead + @(
            "-openings", "file=$book", "format=pgn", "order=random",
            "-repeat", "-games", "2", "-rounds", "$Rounds",
            "-concurrency", "$Concurrency",
            "-resign", "movecount=3", "score=600", "twosided=true",
            "-ratinginterval", "50",
            "-pgnout", "file=$pgn"
        )
        if (-not $NoDrawStop) { $fcArgs += @("-draw", "movenumber=40", "movecount=8", "score=10") }
        # Each opponent its own number, so that the opponents do not all
        # get the same openings.
        if ($openingSeed -gt 0) { $fcArgs += @("-srand", "$($openingSeed * 100 + $oppIndex)") }
        Write-Step "Trinity vs $($o.Name) $($o.Version) (CCRL $($o.Rating))"
        # Threaded runs: while the match plays, a helper notes every 10
        # seconds how much processor time each engine's programs have used
        # (referee, 18 December 2026: see the threads at work inside a
        # match, not only when the engine is started alone).
        $sampler = $null
        $sampleFile = Join-Path $results "$name.cpu.txt"
        if ($threaded) {
            try {
                $sampler = Start-Job -ArgumentList @(@($trinity, $oppExe), $sampleFile) -ScriptBlock {
                    param($Paths, $OutFile)
                    $names = @($Paths | ForEach-Object { [IO.Path]::GetFileNameWithoutExtension($_); [IO.Path]::GetFileName($_) } | Select-Object -Unique)
                    $inv = [Globalization.CultureInfo]::InvariantCulture
                    $seen = @{}
                    while ($true) {
                        foreach ($p in @(Get-Process -Name $names -ErrorAction SilentlyContinue)) {
                            try {
                                $path = $p.Path
                                if ($path -and ($Paths -contains $path)) {
                                    $seen["$($p.Id) $($p.StartTime.Ticks)"] = "$path`t$($p.TotalProcessorTime.TotalSeconds.ToString($inv))"
                                }
                            } catch { }
                        }
                        try { Set-Content -LiteralPath $OutFile -Value @($seen.Values) -Encoding UTF8 } catch { }
                        Start-Sleep -Seconds 10
                    }
                }
            } catch { $sampler = $null }
        }
        $old = $ErrorActionPreference
        $ErrorActionPreference = "Continue"
        try {
            & $fastchess @fcArgs | Tee-Object -FilePath $log
        } finally {
            $ErrorActionPreference = $old
            if ($sampler) { try { Stop-Job $sampler; Remove-Job $sampler -Force } catch { } }
        }
        $inMatchNote = ""
        if ($threaded) {
            $inMatchNote = "Processor use in the match: could not be measured"
            try {
                if ($sampler -and (Test-Path -LiteralPath $sampleFile) -and (Test-Path $pgn)) {
                    $inv2 = [Globalization.CultureInfo]::InvariantCulture
                    $cpu = @{}
                    foreach ($row in @(Get-Content -LiteralPath $sampleFile)) {
                        $parts = "$row" -split "`t"
                        if ($parts.Count -eq 2) { $cpu[$parts[0]] = [double]$cpu[$parts[0]] + [double]::Parse($parts[1], $inv2) }
                    }
                    $think = Get-ThinkingSeconds $pgn
                    $bits = @()
                    foreach ($who in @(@("Trinity", $trinity), @($o.Name, $oppExe))) {
                        $thought = [double]$think[$who[0]]
                        $used = [double]$cpu[$who[1]]
                        if ($thought -ge 30 -and $used -gt 0) {
                            $bits += "$($who[0]) kept $(($used / $thought).ToString('0.0', $inv2)) cores busy over $([Math]::Round($thought)) seconds of thought"
                        }
                    }
                    if ($bits.Count -eq 2) { $inMatchNote = "Processor use in the match: $($bits -join '; ')" }
                }
            } catch { }
        }

        $text = Get-Content $log -Raw
        # Threaded runs: the match program itself names an engine that
        # lacks an option it was told to set; put that in the result.
        $matchNote = ""
        if ($threaded) {
            $missing = @([regex]::Matches("$text", "(?m)^Warning; (.+?) doesn't have option (\S+)") |
                ForEach-Object { "$($_.Groups[1].Value) has no $($_.Groups[2].Value) option" } | Sort-Object -Unique)
            $matchNote = if ($missing.Count -gt 0) { "Match program: $($missing -join '; ')" } else { "Match program: no engine lacked an option it was given" }
        }
        $eloLine = ($text -split "`n" | Where-Object { $_ -match "^Elo:" } | Select-Object -Last 1)
        $gamesLine = ($text -split "`n" | Where-Object { $_ -match "^Games:" } | Select-Object -Last 1)
        $timeLosses = 0
        if (Test-Path $pgn) { $timeLosses = @(Select-String -Path $pgn -Pattern "time forfeit" -SimpleMatch).Count }
        $inv = [Globalization.CultureInfo]::InvariantCulture
        if ("$eloLine" -match "^Elo:\s*(-?[0-9.]+)\s*\+/-\s*([0-9.]+)") {
            $diff = [double]::Parse($Matches[1], $inv)
            $margin = [double]::Parse($Matches[2], $inv)
            if ($null -eq $o.Rating) {
                $lines += ("vs {0}: Elo difference {1:+0;-0;0} +/- {2:0} (Trinity's point of view)" -f
                    $o.Name, [Math]::Round($diff), $margin)
                if ($gamesLine) { $lines += "   $("$gamesLine".Trim())" }
                if ($openingSeed -gt 0 -and (Test-Path $pgn)) {
                    try { $lines += "   By round (Trinity as White, then as Black; W win, D draw, L loss): $(Get-RoundResults $pgn)" } catch { }
                }
                if ($oppNote) { $lines += "   NOTE: $oppNote" }
                if ($matchNote) { $lines += "   $matchNote" }
                if ($coresNote) { $lines += "   $coresNote" }
                if ($inMatchNote) { $lines += "   $inMatchNote" }
                continue
            }
            $est = $o.Rating + $diff
            $lines += ("vs {0} {1} (CCRL {2}): Elo difference {3:+0;-0;0} +/- {4:0} -> Trinity about {5:0}" -f
                $o.Name, $o.Version, $o.Rating, [Math]::Round($diff), $margin, $est)
            if ($margin -gt 0) {
                $w = 1.0 / ($margin * $margin)
                $sumW += $w; $sumWR += $w * $est
            }
        } else {
            $label = if ($null -eq $o.Rating) { $o.Name } else { "$($o.Name) $($o.Version) (CCRL $($o.Rating))" }
            $lines += "vs ${label}: no usable result (too few games, or one side won everything)"
        }
        if ($gamesLine) { $lines += "   $("$gamesLine".Trim())" }
        if ($openingSeed -gt 0 -and (Test-Path $pgn)) {
            try { $lines += "   By round (Trinity as White, then as Black; W win, D draw, L loss): $(Get-RoundResults $pgn)" } catch { }
        }
        if ($timeLosses -gt 0) { $lines += "   Games lost on time (either side): $timeLosses" }
        if ($threaded -and (Test-Path $pgn)) {
            $illegal = @(Select-String -Path $pgn -Pattern "illegal move" -SimpleMatch).Count
            $crashes = @(Select-String -Path $pgn -Pattern "disconnect" -SimpleMatch).Count + @(Select-String -Path $pgn -Pattern "stall" -SimpleMatch).Count
            $lines += "   Crashes or hangs (either side): $crashes; illegal moves: $illegal"
        }
        if ($oppNote) { $lines += "   NOTE: $oppNote" }
        if ($matchNote) { $lines += "   $matchNote" }
        if ($coresNote) { $lines += "   $coresNote" }
        if ($inMatchNote) { $lines += "   $inMatchNote" }
        # fastchess lists each player's own timeouts at the end of the match.
        if ($text -match "Player: Trinity\s+Timeouts: (\d+)" -and [int]$Matches[1] -gt 0) {
            $lines += "   ...of which Trinity lost on time: $($Matches[1])"
        }
    }

    $hours = [Math]::Round(((Get-Date) - $started).TotalHours, 1)
    $title = if ($Vs) { "MATCH RESULT" } else { "CALIBRATION RESULT" }
    $threadText = if ($threaded) { "Trinity on $Threads thread(s), opponents on $OppThreads thread(s), hash $Hash MB a thread" } else { "1 thread each" }
    $summary = @("$title for '$runLabel' (bench $bench)",
        "Machine: $(Get-MachineLabel) ($Concurrency games at a time$(if ($Affinity) { ", processors $Affinity" })), tc $TC, $threadText") + $lines
    if ($sumW -gt 0) {
        $estimate = $sumWR / $sumW
        $error95 = 1.0 / [Math]::Sqrt($sumW)
        if ($threaded) {
            $summary += ("RATING AGAINST THIS POOL (Trinity on {2} thread(s), opponents on {3}): about {0:0} (statistical +/- {1:0}). Not a CCRL figure: compare it with a 1-thread run of the same night." -f $estimate, $error95, $Threads, $OppThreads)
        } else {
            $summary += ("ESTIMATED CCRL RATING (1 CPU): about {0:0} (statistical +/- {1:0}; real uncertainty about +/- 50-100)" -f $estimate, $error95)
            $summary += ("Top-100 line: {0} (#100 on the CCRL 40/15 list of 9 October 2026). Difference: {1:+0;-0;0} Elo" -f $top100, ($estimate - $top100))
        }
    }
    $summary += "Duration: $hours hours. Logs: sprt\results\${stamp}_calibration_*"
    $summaryText = $summary -join "`r`n"
    Set-Content -Path (Join-Path $results "${stamp}_calibration.summary.txt") -Value $summaryText
    $latest = if ($Vs) { "LATEST-MATCH.txt" } else { "LATEST-CALIBRATION.txt" }
    Set-Content -Path (Join-Path $results $latest) -Value $summaryText

    # Publish the summary and Trinity's lost games in the repository
    # (test-results/ and games/), so the advisor and Scout can study them.
    if ($NoPublish) {
        Write-Host "Not published (-NoPublish): the summary and the games stay in sprt\results."
    } else {
        try {
            Publish-CalibrationRecord $stamp $runLabel $summaryText $pgnFiles
        } catch {
            Write-Warn "Could not save the games and summary on GitHub: $($_.Exception.Message)"
        }
    }

    Write-Host ""
    Write-Host "==================================================================" -ForegroundColor Cyan
    foreach ($s in $summary) { Write-Host $s }
    Write-Host "==================================================================" -ForegroundColor Cyan
    Write-Host "Copy the lines above and paste them to Claude."
    Write-Host "(They are also saved in sprt\results\$latest)"
} catch {
    Write-UnexpectedError $_
    exit 1
} finally {
    Stop-KeepAwake $keepAwake
}
