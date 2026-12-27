# 16 king buckets (owner's decision, 18 October 2026; NETWORK.md section 6):
# main's 1024 recipe EXACTLY as it was (from scratch, 600 superbatches, LR
# 0.001 cosine, WDL 0.5, batch 16384, 1024 neurons, 8 output buckets, the
# same 3.65 billion positions in sprt\coder2\data\big-1..4.data) with ONE
# change: 16 king buckets instead of 8 (layout in src/nnue.rs on branch
# net-kb16). Publishes a net-kb16-<date> branch for an SPRT test.
# Double-click tools\net\KB16-Network.bat (dry run first:
# tools\net\Dry-Run-KB16.bat, about 5 minutes).
# The same script makes the CONTROL run (advisor and owner, 18 October):
# -KingBuckets 8 -Seed <n> -Tag control is main's recipe unchanged with a
# new random start, on the same data files as the 16-bucket run, to
# measure how much two from-scratch runs differ
# (tools\net\Control-Network.bat).
#
# Resumable training (advisor and Scout, 12 November): a run longer than a
# night is queued as parts with the same arguments and -Resume, each part
# ending at its -StopAt superbatch; a part that is stopped (DISTURBED) or
# run again continues from the run's newest complete checkpoint (saved
# every 50 superbatches), and the parts follow one uninterrupted run (the
# same data order and learning rate). -From <tag> starts from another
# run's newest checkpoint instead of from scratch: with -Superbatches equal
# to that run's length and -StopAt beyond it, the extra superbatches run at
# the final learning rate (lowlr-tail). Dry run with -Resume checks the
# resume on the GPU (Dry-Run-Resume.bat, about 10 minutes).
#
# Writes only inside sprt\coder2: checkpoints\<name>-<n>, results\
# (train-<name>.log, kb16-<date>.txt), the branch's source and builds.
# Deletes one thing: its own dry-run folder sprt\coder2\dry-kb16 before a
# new dry run. Converts nothing (the data is already there). Publishing
# writes git objects into C:\Trinity\.git and pushes a new branch.

param(
    [int]$Hidden = 1024,
    [string]$Branch = "net-kb16-resume", # engine and trainer (16-bucket layout, resumable training)
    [ValidateSet(8, 16)][int]$KingBuckets = 16,
    [string]$Seed = "",               # weight seed; empty = bullet's default (as main's network)
    [string]$Tag = "kb16",            # name of the run and of the published branch (net-<tag>-<date>)
    [int]$Superbatches = 600,         # the run's planned length (the learning rate reaches its floor there)
    [string]$LearningRate = "0.001",
    [string]$Wdl = "0.5",
    [switch]$Resume,                  # continue this run (same -Tag) from its newest complete checkpoint, if there is one
    [int]$StopAt = 0,                 # end this job at this superbatch (one part of a longer run); 0 = -Superbatches
    [string]$From = "",               # start from the newest checkpoint of another run (its -Tag), e.g. control2
    [int]$Minutes = 0,
    [switch]$MoreData,                # also the second Leela file's parts (second-<n>.data), interleaved as in newdata.ps1 (Scout, 20 November)                # time this job has (the runner sets it for -Resume runs): train what fits, then pause (exit code 3)
    [switch]$Rescored,                # teacher-student (3 December): train on sprt\coder2\rescored\big-<n>.data, the same positions re-scored by tools\net\rescore.ps1
    [switch]$OwnData,                 # Trinity 2.0, turn zero (26 December): add her own games' positions, data\turn0-big-<n>.data (made on AWS, put there by Ayman), blended evenly into big-1..4
    [ValidateRange(0, 100)][int]$OwnPercent = 0, # with -OwnData: her scores are multiplied by this many hundredths (57 to 70; fixed by the check of 27 December, ESTIMATES.md, row turn-zero)
    [switch]$MeasureOnly,             # only read what a score is worth in the Leela parts (about a minute, no training) and publish it, with a sample of 240,000 of their positions; queue it with -DryRun, so that it counts as a short job
    [switch]$MakeRoom,                # only delete what is no longer needed in sprt\coder2 (see Clear-OldFiles), no training; with -DryRun it only lists it. Queue it with -Superbatches 1, so that it counts as a short job
    [string]$L0Clip = "",             # one-byte first layer (23 December): limit for the first-layer weights, 0.249 (needs -Branch net-wide-clip or net-wide-clip2)
    [int]$SaveEvery = 0,              # save the run every this many superbatches, 5 to 50 (needs -Branch net-wide-clip2); 0 = the trainer's own 50
    [switch]$DryRun                   # 1 superbatch, save, check the file loads in the engine; publishes nothing
)

. (Join-Path $PSScriptRoot "net-common.ps1")

# The approval covers this script, not the branch it builds, so the branch
# is pinned here: a newer commit on it needs a new version of this script
# (and Ayman's approval of it).
# net-teacher2048 (4 December): net-kb16-resume plus engine support for a
# 2048-neuron network with 8 king buckets, for the teacher of
# teacher-student (-Hidden 2048 -Branch net-teacher2048). A branch that is
# not listed here is refused.
# net-wide-clip (23 December): net-teacher2048 with one change in the
# trainer: with -L0Clip 0.249 the first-layer weights are kept small enough
# to fit in one byte each (Speed #5 on GitHub's machines: the wide build
# with one-byte columns ran 11% to 19% more positions a second). Its
# engine is net-teacher2048's, unchanged.
# net-wide-clip2 (23 December, the referee's fix): net-wide-clip with one
# more change in the trainer: -SaveEvery sets how often the run is saved
# (every 50 superbatches before; at 60 to 80 seconds a superbatch a stop by
# the keyboard could lose over an hour). The same run may be continued
# under either branch: the saved files are the same.
$PinnedBranches = @{ "net-kb16-resume" = "6c4e8af396"; "net-teacher2048" = "238fccd5dc"; "net-wide-clip" = "78ea42c415"; "net-wide-clip2" = "975e9a805b" }

# Complete checkpoints of a run (its tag), oldest first: folders
# trinity-<yyyyMMdd>-<HHmm>-<tag>-<N> whose optimiser state and network were
# both written (quantised.bin is the last file bullet saves).
function Find-RunCheckpoints([string[]]$Dirs, [string]$RunTag) {
    $pattern = '^(trinity-\d{8}-\d{4}-' + [regex]::Escape($RunTag) + ')-(\d+)$'
    $found = @()
    foreach ($d in $Dirs) {
        if (-not (Test-Path -LiteralPath $d)) { continue }
        foreach ($c in Get-ChildItem -LiteralPath $d -Directory) {
            if ($c.Name -notmatch $pattern) { continue }
            $id = $Matches[1]
            $n = [int]$Matches[2]
            if (-not (Test-Path -LiteralPath (Join-Path $c.FullName "quantised.bin"))) { continue }
            $state = Join-Path $c.FullName "optimiser_state"
            $missing = @("weights.bin", "momentum.bin", "velocity.bin" | Where-Object { -not (Test-Path -LiteralPath (Join-Path $state $_)) })
            if ($missing.Count) { continue }
            $found += [pscustomobject]@{ Path = $c.FullName; NetId = $id; Superbatch = $n }
        }
    }
    return @($found | Sort-Object NetId, Superbatch)
}

# Run the trainer with the run's settings, keeping its output in a log.
function Invoke-Trainer([string]$Exe, [string[]]$TrainArgs, [string]$LogFile, [string]$InDir) {
    $env:TRINITY_HIDDEN = "$Hidden"
    $env:TRINITY_KING_BUCKETS = "$KingBuckets"
    if ($Seed) { $env:TRINITY_SEED = $Seed }
    if ($L0Clip) { $env:TRINITY_L0_CLIP = $L0Clip }
    if ($SaveEvery -gt 0) { $env:TRINITY_SAVE_EVERY = "$SaveEvery" }
    Push-Location $InDir
    try {
        $old = $ErrorActionPreference
        $ErrorActionPreference = "Continue"
        & $Exe $TrainArgs 2>&1 | Tee-Object -FilePath $LogFile | Out-Host
        $code = $LASTEXITCODE
        $ErrorActionPreference = $old
        if ($code -ne 0) { Stop-WithMessage "The trainer failed (exit code $code). See $LogFile" }
    } finally {
        Pop-Location
        Remove-Item Env:TRINITY_HIDDEN -ErrorAction SilentlyContinue
        Remove-Item Env:TRINITY_KING_BUCKETS -ErrorAction SilentlyContinue
        Remove-Item Env:TRINITY_SEED -ErrorAction SilentlyContinue
        Remove-Item Env:TRINITY_L0_CLIP -ErrorAction SilentlyContinue
        Remove-Item Env:TRINITY_SAVE_EVERY -ErrorAction SilentlyContinue
    }
}

# Smallest and largest of the first $Count two-byte numbers of a saved
# network (its first-layer weights).
function Get-FirstLayerRange([string]$File, [int]$Count) {
    $bytes = [IO.File]::ReadAllBytes($File)
    if ($bytes.Length -lt 2 * $Count) { Stop-WithMessage "$File is too short to hold $Count first-layer weights." }
    $vals = New-Object 'int16[]' $Count
    [Buffer]::BlockCopy($bytes, 0, $vals, 0, 2 * $Count)
    $min = [int16]::MaxValue; $max = [int16]::MinValue
    foreach ($v in $vals) { if ($v -lt $min) { $min = $v }; if ($v -gt $max) { $max = $v } }
    return [pscustomobject]@{ Min = [int]$min; Max = [int]$max }
}

# One-byte first layer (-L0Clip): every first-layer weight of a saved
# network must fit in one byte. They are the file's first KingBuckets x
# 768 x Hidden numbers of two bytes each. Returns a line for the reports;
# stops the job if a weight is outside -127..127 (the limit did not work).
function Test-OneByte([string]$File) {
    $range = Get-FirstLayerRange $File ($KingBuckets * 768 * $Hidden)
    $note = "first-layer weights limited to +/- $L0Clip; in the saved network they run from $($range.Min) to $($range.Max)"
    Write-Host "One-byte check: $note"
    if ($range.Min -lt -127 -or $range.Max -gt 127) { Stop-WithMessage "The saved network's first-layer weights run from $($range.Min) to $($range.Max): they do not all fit in one byte (-127 to 127), so the limit did not work." }
    return $note
}

# Mean training loss of one superbatch, from a checkpoint's log.txt
# (lines "superbatch,batch,loss" of the part that saved it).
function Get-SuperbatchLoss([string]$CheckpointDir, [int]$Number) {
    $vals = @(Get-Content -LiteralPath (Join-Path $CheckpointDir "log.txt") | ForEach-Object {
            $f = $_ -split ','
            if ($f.Count -eq 3 -and [int]$f[0] -eq $Number) { [double]::Parse($f[2], [Globalization.CultureInfo]::InvariantCulture) }
        })
    if (-not $vals.Count) { Stop-WithMessage "No losses for superbatch $Number in $CheckpointDir\log.txt." }
    return ($vals | Measure-Object -Average).Average
}

# -MakeRoom. DELETES, inside this script's own folder sprt\coder2 only:
# (1) rescored\big-1..4.data, the re-scored positions of 5 December (the
#     student trained on them failed; rescore.ps1 makes them again in 45
#     minutes);
# (2) old saved steps of the one-byte run (checkpoints\...-wideclip-<n>):
#     all but the newest three and every hundredth. The run continues from
#     the newest one. No other run's checkpoints are looked at.
# With $ListOnly nothing is deleted.
function Clear-OldFiles([bool]$ListOnly) {
    $gone = @()
    $gone += @(1..4 | ForEach-Object { Join-Path (Join-Path $script:Out "rescored") "big-$_.data" } | Where-Object { Test-Path -LiteralPath $_ })
    $steps = @(Find-RunCheckpoints @((Join-Path $script:Out "checkpoints")) "wideclip")
    $keep = @($steps | Select-Object -Last 3 | ForEach-Object { $_.Path })
    $gone += @($steps | Where-Object { $keep -notcontains $_.Path -and $_.Superbatch % 100 -ne 0 } | ForEach-Object { $_.Path })
    $bytes = [long]0
    foreach ($g in $gone) {
        $size = [long](@(Get-ChildItem -LiteralPath $g -Recurse -File -Force) | Measure-Object -Property Length -Sum).Sum
        $bytes += $size
        Write-Host "$(if ($ListOnly) { 'Would delete' } else { 'Deleting' }) $(Split-Path (Split-Path $g) -Leaf)\$(Split-Path $g -Leaf) ($([Math]::Round($size / 1GB, 2)) GB)"
        if (-not $ListOnly) { Remove-Item -LiteralPath $g -Recurse -Force }
    }
    return "$(if ($ListOnly) { 'could be freed' } else { 'freed' }): $([Math]::Round($bytes / 1GB)) GB in $($gone.Count) items; kept steps of the one-byte run: $(@($steps | Where-Object { $gone -notcontains $_.Path } | ForEach-Object { $_.Superbatch }) -join ', ')"
}

# Her own positions (-OwnData): writes sprt\coder2\blend\big-1..4.data, each
# a Leela part with a quarter of her positions strewn evenly through it
# (tools\net\mix.rs, "blend"), so that every stretch of training sees both
# sources in the same shares. Her scores are brought to the scale of the
# Leela data by $Percent; both sources are measured against their games'
# results first ("measure"), and nothing is written if hers do not read as
# they did in the cloud (K 624). The Leela parts and the downloaded files
# are only read. Files that are already there (a later
# part of the same run) are used as they are.
function Get-OwnData([string[]]$LeelaFiles, [string]$DownloadDir, [int]$Percent) {
    $blendDir = Get-OutDir "blend"
    $note = Join-Path $blendDir "blend.txt"     # written last: its presence says that all is ready
    $ready = @($LeelaFiles | ForEach-Object { Join-Path $blendDir (Split-Path $_ -Leaf) })
    if ((Test-Path -LiteralPath $note) -and -not @($ready | Where-Object { -not (Test-Path -LiteralPath $_) }).Count) {
        Get-Content -LiteralPath $note | ForEach-Object { Write-Host $_ }
        return $ready
    }
    $downloads = @(1..9 | ForEach-Object { Join-Path $DownloadDir "turn0-big-$_.data" } | Where-Object { Test-Path -LiteralPath $_ })
    if (-not $downloads.Count) { Stop-WithMessage "-OwnData: no turn0-big-<n>.data files in $DownloadDir (the files downloaded from AWS go there)." }
    foreach ($d in $downloads) {
        $size = (Get-Item -LiteralPath $d).Length
        if ($size -lt 32 -or $size % 32 -ne 0) { Stop-WithMessage "-OwnData: $(Split-Path $d -Leaf) has a broken size ($size bytes): an unfinished download?" }
    }
    $total = { param($list) [long]((@($list | Where-Object { Test-Path -LiteralPath $_ } | ForEach-Object { (Get-Item -LiteralPath $_).Length }) | Measure-Object -Sum).Sum) }
    $free = { [IO.DriveInfo]::new([IO.Path]::GetPathRoot($script:Root)).AvailableFreeSpace }
    # What an interrupted start left behind is written again, so it counts as free.
    $needGB = [Math]::Ceiling(((& $total ($LeelaFiles + $downloads)) - (& $total ($ready + @($ready | ForEach-Object { "$_.part" })))) / 1GB) + 35
    if ((& $free) / 1GB -lt $needGB) { Stop-WithMessage "-OwnData: only $([Math]::Floor((& $free) / 1GB)) GB free; $needGB GB are needed (the blended files plus 35 GB spare). -MakeRoom frees some." }
    Write-Step "Preparing her own positions: measuring the scores of both sources"
    $mixer = Join-Path $blendDir "mix$($script:ExeSuffix)"
    Invoke-Native rustc @("--edition", "2021", "-O", "-o", $mixer, (Join-Path $PSScriptRoot "mix.rs"))
    $lines = @((Get-NativeOutput $mixer (@("measure") + $LeelaFiles + $downloads)) -split "`n" | Where-Object { $_ -like "MEASURE *" })
    if ($lines.Count -ne $LeelaFiles.Count + $downloads.Count) { Stop-WithMessage "-OwnData: the scores could not be measured." }
    $scale = @($lines | ForEach-Object {
            if ($_ -notmatch ', K (-?[\d.]+),') { Stop-WithMessage "-OwnData: cannot read '$_'." }
            [double]::Parse($Matches[1], [Globalization.CultureInfo]::InvariantCulture)
        })
    $leela = $scale[0..($LeelaFiles.Count - 1)]
    $kLeela = ($leela | Measure-Object -Average).Average
    $kOwn = ($scale[$LeelaFiles.Count..($scale.Count - 1)] | Measure-Object -Average).Average
    # The control: the Leela parts among themselves must read the same.
    $spread = 100 * (($leela | Measure-Object -Maximum).Maximum - ($leela | Measure-Object -Minimum).Minimum) / $kLeela
    # Names without folders: these lines are published.
    $report = @($lines | ForEach-Object { $_ -replace '^MEASURE .*[\\/]', 'MEASURE ' })
    $report += "SCORES: K $([Math]::Round($kLeela)) in the Leela data (its parts differ by $([Math]::Round($spread, 1))%), $([Math]::Round($kOwn)) in her own; her scores are multiplied by $Percent%"
    if ([Math]::Abs($kOwn - 624) -gt 62 -or $spread -gt 5) {
        $report | ForEach-Object { Write-Host $_ }
        Stop-WithMessage "-OwnData: the scores do not read as expected (K of her own $([Math]::Round($kOwn)), 562 to 686 expected; the Leela parts differ by $([Math]::Round($spread, 1))%, 5% allowed). Nothing was trained."
    }
    foreach ($d in $downloads) {
        $sum = (Get-FileHash -LiteralPath $d -Algorithm SHA256).Hash.Substring(0, 16).ToLowerInvariant()
        $report += "$(Split-Path $d -Leaf): $((Get-Item -LiteralPath $d).Length) bytes, fingerprint $sum"
    }
    for ($k = 0; $k -lt $LeelaFiles.Count; $k++) {
        Write-Step "Blending her positions into $(Split-Path $LeelaFiles[$k] -Leaf) ($($k + 1) of $($LeelaFiles.Count))"
        Invoke-Native $mixer (@("blend", "$(3001 + $k)", "$Percent", "$($ready[$k]).part", $LeelaFiles[$k], "$($k + 1)", "$($LeelaFiles.Count)") + $downloads)
        Move-Item -LiteralPath "$($ready[$k]).part" -Destination $ready[$k] -Force
    }
    if ((& $total $ready) -ne (& $total ($LeelaFiles + $downloads))) { Stop-WithMessage "-OwnData: the blended files do not have the size of both sources together." }
    Set-Content -Path $note -Value ($report -join "`n")
    $report | ForEach-Object { Write-Host $_ }
    return $ready
}

$keepAwake = $null
try {
    Assert-Tools
    Show-DiskSpace
    if ($script:OnWindows -and -not $env:CUDA_PATH) {
        Stop-WithMessage "The NVIDIA CUDA Toolkit is not installed (or this window was opened before installing it)."
    }
    if ($script:OnWindows) {
        # At the start of every part, so the log also shows that the driver stayed.
        $smiLines = @()
        try { $smiLines = @(& nvidia-smi 2>$null) } catch { }
        $driverCheck = Test-CudaDriver $smiLines $env:CUDA_PATH
        if ($driverCheck.State -eq "old") { Stop-WithMessage $driverCheck.Text }
        Write-Host $driverCheck.Text
    }
    Invoke-Native git @("-C", $script:Root, "fetch", "--prune", "origin")
    if (-not $PinnedBranches.ContainsKey($Branch)) {
        Stop-WithMessage "Branch $Branch is not one this script was approved for ($(($PinnedBranches.Keys | Sort-Object) -join ', '))."
    }
    $head = Get-BranchSha $Branch
    if ($head.Substring(0, 10) -ne $PinnedBranches[$Branch]) {
        Stop-WithMessage "Branch $Branch is at $head, but this script was approved for $($PinnedBranches[$Branch])."
    }
    # Only the engine of net-teacher2048 loads a network wider than 1024,
    # and only 2048 neurons with 8 king buckets: refuse anything else now,
    # not after the training.
    if ($Hidden -gt 1024 -and ($Hidden -ne 2048 -or $KingBuckets -ne 8 -or @("net-teacher2048", "net-wide-clip", "net-wide-clip2") -notcontains $Branch)) {
        Stop-WithMessage "A network wider than 1024 needs -Hidden 2048 -KingBuckets 8 -Branch net-teacher2048, net-wide-clip or net-wide-clip2 (the only engines that load one)."
    }
    # The save interval: only the trainer of net-wide-clip2 knows it (an
    # older trainer would save every 50 and say nothing).
    if ($SaveEvery -ne 0) {
        if ($Branch -ne "net-wide-clip2") { Stop-WithMessage "-SaveEvery needs -Branch net-wide-clip2 (the only trainer that knows it)." }
        if ($SaveEvery -lt 5 -or $SaveEvery -gt 50) { Stop-WithMessage "-SaveEvery must be between 5 and 50 superbatches." }
    }
    # One-byte first layer: only the trainer of net-wide-clip knows the
    # limit (an older trainer would train without it and say nothing), and
    # only a limit of at most 0.249 makes every saved weight fit in a byte.
    if ($L0Clip) {
        if (@("net-wide-clip", "net-wide-clip2") -notcontains $Branch) { Stop-WithMessage "-L0Clip needs -Branch net-wide-clip or net-wide-clip2 (the only trainers that know it)." }
        if ($L0Clip -notmatch '^0\.\d{1,4}$') { Stop-WithMessage "-L0Clip must be a number such as 0.249." }
        $clipValue = [double]::Parse($L0Clip, [Globalization.CultureInfo]::InvariantCulture)
        if ($clipValue -le 0 -or $clipValue -gt 0.249) { Stop-WithMessage "-L0Clip must be above 0 and at most 0.249 (two parts of 0.249 times 255 is 127, the largest number a byte holds)." }
        if ($From) { Stop-WithMessage "-L0Clip and -From cannot be used together (the other run's weights were not limited)." }
    }
    $target = if ($StopAt -gt 0) { $StopAt } else { $Superbatches }
    if ($target -lt 1 -or $Superbatches -lt 1) { Stop-WithMessage "-Superbatches and -StopAt must be at least 1." }
    $dataDir = Get-OutDir "data"
    $workDir = $script:Out
    if ($DryRun) {
        $workDir = Join-Path $script:Out "dry-$Tag"
        if (Test-Path -LiteralPath $workDir) { Remove-Item -LiteralPath $workDir -Recurse -Force }
        New-Item -ItemType Directory -Force -Path $workDir | Out-Null
        $Superbatches = 1
        $target = 1
        Write-Step "DRY RUN: train 1 superbatch with $KingBuckets king buckets, save, load it in the engine; nothing is published"
    }
    # The same converted positions main's network was trained on (made by Wide-Network.bat).
    $files = @(1..4 | ForEach-Object { Join-Path $dataDir "big-$_.data" } | Where-Object { Test-Path -LiteralPath $_ })
    if ($files.Count -lt 4) { Stop-WithMessage "Expected the 4 converted parts big-1.data .. big-4.data in sprt\coder2\data (found $($files.Count))." }
    if ($MakeRoom) {
        Write-Step "Making room in sprt\coder2 (no training)"
        $room = Clear-OldFiles ([bool]$DryRun)
        Write-Host $room
        Show-DiskSpace
        if ($env:TRINITY_RESULTS_DIR) {
            $nowFree = [Math]::Floor([IO.DriveInfo]::new([IO.Path]::GetPathRoot($script:Root)).AvailableFreeSpace / 1GB)
            Publish-ToResultsRepo "Room on the disk" @{ "nets/room-$(Get-Date -Format 'yyyyMMdd-HHmm').txt" = "$room`n$nowFree GB free now" }
        }
        Write-Good "ROOM: nothing was trained."
        return
    }
    if ($MeasureOnly) {
        Write-Step "Measuring what a score is worth in the Leela data (no training)"
        $mixer = Join-Path (Get-OutDir "blend") "mix$($script:ExeSuffix)"
        Invoke-Native rustc @("--edition", "2021", "-O", "-o", $mixer, (Join-Path $PSScriptRoot "mix.rs"))
        $lines = @((Get-NativeOutput $mixer (@("measure") + $files)) -split "`n" | Where-Object { $_ -like "MEASURE *" } | ForEach-Object { $_.TrimEnd() -replace '^MEASURE .*[\\/]', 'MEASURE ' })
        if ($lines.Count -ne $files.Count) { Stop-WithMessage "The scores could not be measured." }
        $lines | ForEach-Object { Write-Host $_ }
        # A sample for the cloud, where main's network is asked about the
        # same positions (referee, 26 December).
        $sample = Join-Path (Get-OutDir "blend") "leela-sample.data"
        Invoke-Native $mixer (@("sample", $sample, "60000") + $files)
        if ($env:TRINITY_RESULTS_DIR) {
            Publish-ToResultsRepo "What a score is worth in the Leela data, and a sample of it" @{ "nets/scores-$(Get-Date -Format 'yyyyMMdd-HHmm').txt" = ($lines -join "`n") } @{ "nets/leela-sample.data" = $sample }
        }
        Write-Good "MEASURED: nothing was trained."
        return
    }
    if ($MoreData) {
        # The 17 October more-data run's converted parts, read in the same
        # alternating order (big-1, second-1, big-2, second-2, big-3, big-4),
        # so the low-learning-rate end is not mostly one month.
        $second = @(1..9 | ForEach-Object { Join-Path $dataDir "second-$_.data" } | Where-Object { Test-Path -LiteralPath $_ })
        if ($second.Count -eq 0) { Stop-WithMessage "-MoreData: no second-<n>.data files in sprt\coder2\data (New-Data-Network.bat made them on 17 October)." }
        $mixed = @()
        for ($k = 0; $k -lt [Math]::Max($files.Count, $second.Count); $k++) {
            if ($k -lt $files.Count) { $mixed += $files[$k] }
            if ($k -lt $second.Count) { $mixed += $second[$k] }
        }
        $files = $mixed
        Write-Host "Data files in training order: $(($files | ForEach-Object { Split-Path $_ -Leaf }) -join ', ')"
    }
    if ($Rescored) {
        # Teacher-student: the same four parts with the scores written by
        # rescore.ps1. Each must be complete (the same size as its original).
        if ($MoreData) { Stop-WithMessage "-Rescored and -MoreData cannot be used together." }
        $rescoredDir = Join-Path $script:Out "rescored"
        $rescoredFiles = @()
        foreach ($f in $files) {
            $r = Join-Path $rescoredDir (Split-Path $f -Leaf)
            if (-not (Test-Path -LiteralPath $r)) { Stop-WithMessage "-Rescored: $r does not exist. Run tools\net\rescore.ps1 first." }
            if ((Get-Item -LiteralPath $r).Length -ne (Get-Item -LiteralPath $f).Length) { Stop-WithMessage "-Rescored: $r is not the same size as $f (an unfinished re-scoring?)." }
            $rescoredFiles += $r
        }
        $files = $rescoredFiles
        Write-Host "Training on the re-scored positions (sprt\coder2\rescored)."
    }
    $ownNote = ""
    if ($OwnData) {
        if ($MoreData -or $Rescored) { Stop-WithMessage "-OwnData cannot be used together with -MoreData or -Rescored." }
        if ($OwnPercent -lt 50) { Stop-WithMessage "-OwnData needs -OwnPercent (50 to 100): how her scores are brought to the Leela data's scale." }
        $files = @(Get-OwnData $files $dataDir $OwnPercent)
        $ownNote = [string](Get-Content -LiteralPath (Join-Path (Join-Path $script:Out "blend") "blend.txt") -Raw)
    }
    if ($DryRun) { $files = @($files[0]) }
    $drive = [IO.DriveInfo]::new([IO.Path]::GetPathRoot($script:Root))
    $freeGB = [Math]::Floor($drive.AvailableFreeSpace / 1GB)
    if ($freeGB -lt 10) { Stop-WithMessage "Only $freeGB GB free; the checkpoints need about 3 GB and 10 GB are asked for as spare." }
    $positions = [Math]::Round((($files | ForEach-Object { (Get-Item -LiteralPath $_).Length } | Measure-Object -Sum).Sum) / 32 / 1e9, 2)
    $keepAwake = Start-KeepAwake
    $started = Get-Date
    $clipNote = ""
    $resultsDir = Get-OutDir "results"
    $ckptDir = Join-Path $workDir "checkpoints"
    # Checkpoints another run (-From) may come from: this script's own, and
    # those of runs Ayman started by hand in C:\Trinity (Control2).
    $fromDirs = @((Join-Path $script:Out "checkpoints"))
    $handRuns = "C:\Trinity\sprt\coder2\checkpoints"
    if ($script:OnWindows -and (Test-Path -LiteralPath $handRuns) -and ($fromDirs -notcontains $handRuns)) { $fromDirs += $handRuns }

    # 1. Build the trainer from the branch.
    $trainer = Build-NetTrainer $Branch

    $summaryExtra = @()
    if ($DryRun -and $Resume) {
        # Resume check on the GPU, 3 superbatches planned on one data file:
        # A and A2 uninterrupted (A2 shows the GPU's own run-to-run noise), B
        # stopped after superbatch 1 and resumed to 3, then 1 more superbatch
        # past the plan (the final learning rate, as lowlr-tail uses).
        Write-Step "DRY RUN with -Resume: runs A and A2 (3 superbatches each), B (1, then resumed to 3, then 1 more at the final rate)"
        $common = @($LearningRate, $Wdl)
        Invoke-Trainer $trainer (@("part", "3", "3", "dryA") + $common + @("-") + $files) (Join-Path $workDir "dryA.log") $workDir
        Invoke-Trainer $trainer (@("part", "3", "3", "dryA2") + $common + @("-") + $files) (Join-Path $workDir "dryA2.log") $workDir
        Invoke-Trainer $trainer (@("part", "3", "1", "dryB") + $common + @("-") + $files) (Join-Path $workDir "dryB1.log") $workDir
        Invoke-Trainer $trainer (@("part", "3", "3", "dryB") + $common + @((Join-Path $ckptDir "dryB-1")) + $files) (Join-Path $workDir "dryB2.log") $workDir
        Invoke-Trainer $trainer (@("part", "3", "4", "dryB") + $common + @((Join-Path $ckptDir "dryB-3")) + $files) (Join-Path $workDir "dryB3.log") $workDir
        foreach ($c in @("dryA-3", "dryA2-3", "dryB-3", "dryB-4")) {
            if (-not (Test-Path -LiteralPath (Join-Path (Join-Path $ckptDir $c) "quantised.bin"))) { Stop-WithMessage "Checkpoint $c was not saved." }
        }
        $lines = @()
        $worst = 0.0
        $noise = 0.0
        foreach ($sb in @(2, 3)) {
            $a = Get-SuperbatchLoss (Join-Path $ckptDir "dryA-3") $sb
            $a2 = Get-SuperbatchLoss (Join-Path $ckptDir "dryA2-3") $sb
            $b = Get-SuperbatchLoss (Join-Path $ckptDir "dryB-3") $sb
            $noise = [Math]::Max($noise, [Math]::Abs($a2 - $a) / $a)
            $worst = [Math]::Max($worst, [Math]::Abs($b - $a) / $a)
            $lines += ("superbatch {0}: loss A {1:F7}, A2 {2:F7}, B (resumed) {3:F7}" -f $sb, $a, $a2, $b)
        }
        # Get-NativeOutput returns one string: split it before picking the summary line.
        $wAA2 = @((Get-NativeOutput $trainer @("compare", (Join-Path $ckptDir "dryA-3"), (Join-Path $ckptDir "dryA2-3"))) -split "`n" | Where-Object { $_ -like "WEIGHTS:*" })
        $wAB = @((Get-NativeOutput $trainer @("compare", (Join-Path $ckptDir "dryA-3"), (Join-Path $ckptDir "dryB-3"))) -split "`n" | Where-Object { $_ -like "WEIGHTS:*" })
        $lines += "A vs A2 $($wAA2 -join ' ')"
        $lines += "A vs B  $($wAB -join ' ')"
        $tail = Get-SuperbatchLoss (Join-Path $ckptDir "dryB-4") 4
        $lines += ("superbatch 4 (past the plan, final rate): loss {0:F7}" -f $tail)
        $limit = [Math]::Max(3 * $noise, 0.002)
        $lossLine = "largest loss difference: resumed {0:P3}, run-to-run {1:P3}; allowed {2:P3}" -f $worst, $noise, $limit
        $lines += $lossLine
        if ($From) {
            $src = @(Find-RunCheckpoints $fromDirs $From)
            if (-not $src.Count) {
                $lines += "-From ${From}: NO complete checkpoint found"
            } else {
                $probe = Join-Path (Join-Path $src[-1].Path "optimiser_state") "weights.bin"
                $readable = $true
                try { $fs = [IO.File]::OpenRead($probe); $fs.Close() } catch { $readable = $false }
                $lines += "-From ${From}: newest checkpoint $($src[-1].NetId) at superbatch $($src[-1].Superbatch), readable: $readable"
            }
        }
        $lines | ForEach-Object { Write-Host $_ }
        $summaryExtra = $lines
        if ($worst -gt $limit) { Stop-WithMessage "The resumed run differs from the uninterrupted one by more than allowed ($lossLine)." }
        $final = Join-Path (Join-Path $ckptDir "dryB-3") "quantised.bin"
    } else {
        # 2. Train, keeping the trainer's output: from scratch, from this run's
        #    newest checkpoint (-Resume), or from another run's (-From).
        $stamp = Get-Date -Format "yyyyMMdd-HHmm"
        $netId = "trinity-$stamp-$Tag"
        $startFrom = "-"
        $done = 0
        $own = @(Find-RunCheckpoints @($ckptDir) $Tag)
        if ($Resume -and $own.Count) {
            $netId = $own[-1].NetId
            $startFrom = $own[-1].Path
            $done = $own[-1].Superbatch
            Write-Step "Resuming ${netId}: superbatch $done of $Superbatches done"
        } elseif ($From) {
            $src = @(Find-RunCheckpoints $fromDirs $From)
            if (-not $src.Count) { Stop-WithMessage "No complete checkpoint of run '$From' found in $($fromDirs -join ', ')." }
            $startFrom = $src[-1].Path
            $done = $src[-1].Superbatch
            Write-Step "Starting from $($src[-1].NetId) at superbatch $done"
        }
        $stamp = ($netId -split '-')[1..2] -join '-'
        $log = Join-Path $resultsDir "train-$netId.log"
        if ($done -gt 0) { $log = Join-Path $resultsDir "train-$netId-from-$done.log" }
        # With -Minutes (resumable runs under the runner, 16 November): train
        # only the superbatches that fit, at about 0.55 minute each with 8 king
        # buckets and 0.75 with 16 (measured: 0.50 and 0.70), after about 25
        # minutes of builds, the bench and publishing; then pause.
        $paused = $false
        if ($Minutes -gt 0 -and $done -lt $target) {
            $per = if ($KingBuckets -eq 16) { 0.75 } else { 0.55 }
            # 2048 neurons: 72 seconds per superbatch on this PC (the October
            # run, NETWORK.md: 2.4 times the 1024 run), so 1.3 minutes here.
            if ($Hidden -ge 2048) { $per = 1.3 }
            $fit = [int][Math]::Floor(($Minutes - 25) / $per)
            if ($fit -lt 10) { Write-Host "Only $Minutes minutes: too little to train now; pausing."; exit 3 }
            # Within 30 superbatches (about 16 minutes) of the end: finish
            # rather than pause (advisor, 17 November: wdl25-900 paused at
            # 881 of 900). The runner's -Minutes keeps 25 minutes in hand.
            # (About 16 minutes' worth at any speed: 30 superbatches at 0.55
            # minute, 13 at 1.3.)
            $slack = [int][Math]::Round(16.5 / $per)
            if ($done + $fit -lt $target - $slack) {
                $target = $done + $fit
                $paused = $true
                Write-Host "$Minutes minutes available: training to superbatch $target now, the rest at the next start."
            }
        }
        $finalDir = Join-Path $ckptDir "$netId-$target"
        if ($done -ge $target) {
            Write-Host "Nothing to train: superbatch $done is done (this part ends at $target)."
            $finalDir = $startFrom
        } else {
            Write-Step "Training $netId, superbatches $($done + 1) to $target of a $Superbatches-superbatch plan: $Hidden neurons, $KingBuckets king buckets, $positions billion positions (about 30 seconds per superbatch with 1024 neurons and 8 buckets, 72 with 2048)"
            Write-Host "Trainer output is also saved in $log"
            if ($startFrom -eq "-" -and $target -eq $Superbatches) {
                $trainArgs = @("scratch", "$Superbatches", $netId, $LearningRate, $Wdl) + $files
            } else {
                $trainArgs = @("part", "$Superbatches", "$target", $netId, $LearningRate, $Wdl, $startFrom) + $files
            }
            Invoke-Trainer $trainer $trainArgs $log $workDir
        }
        $final = Join-Path $finalDir "quantised.bin"
        if (-not (Test-Path $final)) { Stop-WithMessage "Training finished but $final was not found." }
        # Checked at the end of every part, so that a limit that does not
        # work stops the run at its first pause, not after its last
        # superbatch.
        if ($L0Clip) { $clipNote = Test-OneByte $final }
        if ($target -lt $Superbatches -and $done -ge $target) {
            Write-Good "Nothing to do: $netId is already at superbatch $done (this part ends at $target)."
            return
        }
        if ($target -lt $Superbatches -or $paused) {
            # One part of a longer run: the next part (same arguments, a later
            # -StopAt, or the same job after a pause) continues from this
            # checkpoint. Nothing to publish yet.
            $fmt = { param($t) $t.ToString("yyyy-MM-dd HH:mm") }
            $part = @(
                "$($Tag.ToUpper()) PART DONE: $netId at superbatch $target of $Superbatches (started at $done)",
                "Started $(& $fmt $started); finished $(& $fmt (Get-Date)) ($([Math]::Round(((Get-Date) - $started).TotalHours, 1)) hours)",
                "Last lines of the trainer's log:"
            ) + @(if (Test-Path -LiteralPath $log) { Get-Content -LiteralPath $log -Tail 4 })
            if ($clipNote) { $part = @($part[0], "One-byte check: $clipNote") + @($part[1..($part.Count - 1)]) }
            if ($ownNote) { $part += $ownNote.TrimEnd() }
            Set-Content -Path (Join-Path $resultsDir "$Tag-$stamp-part-$target.txt") -Value ($part -join "`n")
            if ($env:TRINITY_RESULTS_DIR) {
                Publish-ToResultsRepo "Network $Tag-${stamp}: part to superbatch $target" @{ "nets/net-$Tag-$stamp-part-$target.txt" = ($part -join "`n") }
            }
            $part | ForEach-Object { Write-Host $_ }
            if ($paused) {
                Write-Good "Paused at superbatch $target; the next start continues from here."
                exit 3
            }
            Write-Good "Part done. The next part continues from superbatch $target."
            return
        }
    }
    $trained = Get-Date
    $expected = 2 * ($KingBuckets * 768 * $Hidden + $Hidden + 8 * (2 * $Hidden + 1))
    $size = (Get-Item -LiteralPath $final).Length
    if ($size -lt $expected -or $size -ge $expected + 64) { Stop-WithMessage "The saved network has $size bytes; a $Hidden-neuron network with $KingBuckets king buckets has $expected (plus up to 63 bytes of padding)." }
    if ($L0Clip -and -not $clipNote) { $clipNote = Test-OneByte $final }

    # 3. Load it in the engine of the branch (it picks the 16-bucket layout
    #    from the file's size) and run the bench: proves the file and the
    #    engine's layout fit together before any game is played.
    $src = Export-Branch $Branch
    Write-Step "Checking the network in the engine (bench)"
    $oldFlags = $env:RUSTFLAGS
    $env:RUSTFLAGS = "-C target-cpu=native"
    $env:EVALFILE = $final
    try {
        Invoke-Native cargo @("build", "--release", "--manifest-path", (Join-Path $src "Cargo.toml"),
            "--target-dir", (Get-OutDir "target-$Tag"))
    } finally {
        $env:RUSTFLAGS = $oldFlags
        Remove-Item Env:EVALFILE -ErrorAction SilentlyContinue
    }
    $engine = Join-Path (Join-Path (Get-OutDir "target-$Tag") "release") "trinity$($script:ExeSuffix)"
    $bench = (Get-NativeOutput $engine @("bench")) | Select-Object -Last 1
    Write-Host "Bench with the new network: $bench"
    if ($bench -notmatch "nodes") { Stop-WithMessage "The engine did not run its bench with the new network." }
    if ($DryRun) {
        if ($Resume) {
            $report = @("DRY RUN RESUME OK ($(Get-Date -Format 'yyyy-MM-dd HH:mm'), branch $Branch $(Get-BranchSha $Branch))") + $summaryExtra + @("Bench with the resumed network: $bench")
            Set-Content -Path (Join-Path $resultsDir "dry-resume.txt") -Value ($report -join "`n")
            if ($env:TRINITY_RESULTS_DIR) {
                Publish-ToResultsRepo "Dry run: resumable training" @{ "nets/dry-resume-$(Get-Date -Format 'yyyyMMdd-HHmm').txt" = ($report -join "`n") }
            }
        }
        Write-Host ""
        Write-Good "DRY RUN OK: training with $KingBuckets king buckets, saving ($size bytes, the right size) and loading in the engine all worked. Now run the real run (double-click its .bat)."
        return
    }

    # 4. Publish on a new branch on top of net-kb16 (whose engine loads both layouts).
    $netBranch = "net-$Tag-$stamp"
    $seedNote = if ($Seed) { ", weight seed $Seed" } else { "" }
    if ($Rescored) { $seedNote += ", scores re-scored by the 2048 network (teacher-student)" }
    if ($clipNote) { $seedNote += ", $clipNote" }
    if ($OwnData) { $seedNote += ", positions from her own games added" }
    $howNote = if ($From) { "continued from run $From at superbatch $done to $target (plan $Superbatches, final rate past it)" } else { "from scratch, $Superbatches superbatches" }
    $commit = Publish-NetBranch $Branch $netBranch $final `
        "Network $netId ($Hidden neurons, $KingBuckets king buckets; $howNote on $positions billion $(if ($OwnData) { 'Leela and own' } else { 'Leela' }) positions, LR $LearningRate cosine, WDL $Wdl$seedNote)"

    $fmt = { param($t) $t.ToString("yyyy-MM-dd HH:mm") }
    $summary = @(
        "$($Tag.ToUpper()) NETWORK DONE: branch $netBranch (commit $($commit.Substring(0, 10)); $Hidden neurons, $KingBuckets king buckets, $positions billion positions, $howNote$seedNote)",
        "Started $(& $fmt $started); training finished $(& $fmt $trained) ($([Math]::Round(($trained - $started).TotalHours, 1)) hours)",
        "Bench with the new network: $bench",
        "Last lines of the trainer's log ($log):"
    ) + @(if (Test-Path -LiteralPath $log) { Get-Content -LiteralPath $log -Tail 6 })
    Set-Content -Path (Join-Path $resultsDir "$Tag-$stamp.txt") -Value ($summary -join "`n")
    # Under the runner the network itself went to trinity-results
    # (Publish-NetBranch); its summary goes next to it.
    if ($env:TRINITY_RESULTS_DIR) {
        Publish-ToResultsRepo "Network ${netBranch}: summary" @{ "nets/$netBranch.txt" = ($summary -join "`n") }
    }
    Write-Host ""
    Write-Host "---------------- copy from here ----------------" -ForegroundColor Cyan
    $summary | ForEach-Object { Write-Host $_ }
    Write-Host "---------------- to here ----------------" -ForegroundColor Cyan
    Write-Good "Done. Paste the text between the lines to Claude (it is also saved in sprt\coder2\results\$Tag-$stamp.txt)."
} catch {
    Write-UnexpectedError $_
    exit 1
} finally {
    Stop-KeepAwake $keepAwake
}
