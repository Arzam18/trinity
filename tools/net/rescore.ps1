# Teacher-student, step 1 (Ayman, 3 December 2026: "lets start
# teacher-student"; ESTIMATES.md, "Plan after 1.2", table B): re-score the
# 3.65 billion training positions with the 2048-neuron network.
#
# The teacher is the 2048 network trained on 4 and 5 December the way
# main's network was (advisor's note of 4 December). It judges positions
# better than main's 1024 network: +56.7 +/- 9.9 Elo at equal node counts
# (the gate match of 5 December; the bar was +25) but is too slow to play
# with. This script lets it grade the training positions; the next step
# trains a 1024 network on those grades (kb16.ps1 -Rescored).
#
# Reads sprt\coder2\data\big-1.data .. big-4.data and never changes them.
# Writes new files sprt\coder2\rescored\big-1.data .. big-4.data: the same
# positions in the same order, each score replaced by a blend of the old
# score and the 2048 network's own (-Blend 50: half and half). About 117 GB
# in all, 1 to 3 hours. A part that is finished is not done again, so a
# stopped job carries on with the next part when it is queued again.
#
# Writes only inside sprt\coder2 (the branch's build, rescored\, results\).
# Deletes only its own unfinished output (rescored\big-<n>.data.part) before
# redoing that part, and with -DryRun its own folder sprt\coder2\dry-rescore.
# Renames its own finished part from big-<n>.data.part to big-<n>.data.
#
# The engine command `trinity rescore` lives on the branch net-rescore2:
# the October 2048 engine plus that one command (branch net-rescore), with
# the teacher of 5 December as its network.

param(
    [string]$Branch = "net-rescore2",       # engine with the 2048 teacher and the rescore command
    [ValidateRange(0, 100)][int]$Blend = 50, # hundredths of the 2048 network's score in the new score
    [switch]$DryRun,                         # the first 2 million positions of big-1.data only; leaves nothing behind
    [ValidateRange(0, 1000)][int]$SpareGB = 60 # free space that must remain when all parts are written (the runner starts no job under 50 GB free)
)

. (Join-Path $PSScriptRoot "net-common.ps1")

# The commit of each branch this script was approved for (an approval of
# this file covers the code it builds).
$PinnedBranches = @{ "net-rescore2" = "8c2288fb4d" }
$DryPositions = 2000000

$keepAwake = $null
try {
    Assert-Tools
    Show-DiskSpace
    Invoke-Native git @("-C", $script:Root, "fetch", "--prune", "origin")
    if (-not $PinnedBranches.ContainsKey($Branch)) {
        Stop-WithMessage "Branch $Branch is not one this script was approved for ($(($PinnedBranches.Keys | Sort-Object) -join ', '))."
    }
    $head = Get-BranchSha $Branch
    if ($head.Substring(0, 10) -ne $PinnedBranches[$Branch]) {
        Stop-WithMessage "Branch $Branch is at $head, but this script was approved for $($PinnedBranches[$Branch])."
    }

    $dataDir = Get-OutDir "data"
    $parts = @(1..4 | ForEach-Object { Join-Path $dataDir "big-$_.data" } | Where-Object { Test-Path -LiteralPath $_ })
    if ($parts.Count -lt 4) { Stop-WithMessage "Expected the 4 converted parts big-1.data .. big-4.data in sprt\coder2\data (found $($parts.Count))." }
    if ($DryRun) {
        $parts = @($parts[0])
        $toDir = Join-Path $script:Out "dry-rescore"
        if (Test-Path -LiteralPath $toDir) { Remove-Item -LiteralPath $toDir -Recurse -Force }
        New-Item -ItemType Directory -Force -Path $toDir | Out-Null
        Write-Step "DRY RUN: re-score the first $DryPositions positions of big-1.data, check the result, leave nothing behind"
    } else {
        $toDir = Get-OutDir "rescored"
    }

    # What is still to do, and whether it fits.
    $todo = @()
    foreach ($p in $parts) {
        $size = (Get-Item -LiteralPath $p).Length
        if ($size % 32 -ne 0) { Stop-WithMessage "$p is not a whole number of positions ($size bytes)." }
        $final = Join-Path $toDir (Split-Path $p -Leaf)
        $done = (-not $DryRun) -and (Test-Path -LiteralPath $final) -and ((Get-Item -LiteralPath $final).Length -eq $size)
        $todo += [pscustomobject]@{ In = $p; Final = $final; Size = $size; Done = $done }
    }
    $writeBytes = if ($DryRun) { [Math]::Min($todo[0].Size, [int64]$DryPositions * 32) } else { (($todo | Where-Object { -not $_.Done } | ForEach-Object { $_.Size } | Measure-Object -Sum).Sum) }
    $drive = [IO.DriveInfo]::new([IO.Path]::GetPathRoot($script:Root))
    $freeGB = [Math]::Floor($drive.AvailableFreeSpace / 1GB)
    $needGB = [Math]::Ceiling($writeBytes / 1GB)
    Write-Host "To write: $needGB GB. Free now: $freeGB GB. Kept spare: $SpareGB GB."
    if ($freeGB - $needGB -lt $SpareGB) {
        Stop-WithMessage "Not enough room: $needGB GB to write and $SpareGB GB to keep spare, but only $freeGB GB free. Nothing was written."
    }

    $exe = Build-NetEngine $Branch
    $threads = [Math]::Max(1, [Environment]::ProcessorCount - 2)
    $keepAwake = Start-KeepAwake
    $started = Get-Date
    $stamp = $started.ToString("yyyyMMdd-HHmm")
    $report = @()
    $positions = [int64]0

    foreach ($t in $todo) {
        $name = Split-Path $t.In -Leaf
        if ($t.Done) {
            Write-Host "$name is already re-scored ($([Math]::Round($t.Size / 32 / 1e9, 3)) billion positions); skipped."
            $report += "${name}: done in an earlier run"
            continue
        }
        $part = "$($t.Final).part"
        if (Test-Path -LiteralPath $part) { Remove-Item -LiteralPath $part -Force }
        Write-Step "Re-scoring $name ($([Math]::Round($t.Size / 32 / 1e9, 3)) billion positions, $threads threads, blend $Blend)"
        $rsArgs = @("rescore", $t.In, $part, "$Blend", "$threads")
        if ($DryRun) { $rsArgs += "$DryPositions" }
        $oldPref = $ErrorActionPreference
        $ErrorActionPreference = "Continue"
        try {
            $text = @(& $exe @rsArgs 2>&1 | ForEach-Object { Write-Host $_; "$_" })
            $code = $LASTEXITCODE
        } finally {
            $ErrorActionPreference = $oldPref
        }
        $line = @($text | Where-Object { $_ -like "RESCORED *" }) | Select-Object -Last 1
        if ($code -ne 0 -or -not $line) {
            Stop-WithMessage "Re-scoring $name failed (exit code $code). Last lines: $(($text | Select-Object -Last 3) -join ' / ')"
        }
        $expected = if ($DryRun) { [Math]::Min($t.Size, [int64]$DryPositions * 32) } else { $t.Size }
        $written = (Get-Item -LiteralPath $part).Length
        if ($written -ne $expected) { Stop-WithMessage "${name}: $written bytes written, $expected expected." }
        Move-Item -LiteralPath $part -Destination $t.Final -Force
        $positions += $written / 32
        $report += "${name}: $line"
    }

    $finished = Get-Date
    $allDone = @($todo | Where-Object { -not (Test-Path -LiteralPath $_.Final) }).Count -eq 0
    $freeAfter = [Math]::Floor(([IO.DriveInfo]::new([IO.Path]::GetPathRoot($script:Root))).AvailableFreeSpace / 1GB)
    $fmt = { param($t) $t.ToString("yyyy-MM-dd HH:mm") }
    $title = if ($DryRun) { "RESCORE DRY RUN OK" } elseif ($allDone) { "RESCORE DONE: all 4 parts are in sprt\coder2\rescored" } else { "RESCORE: not all parts are done" }
    $summary = @(
        "$title (teacher: branch $Branch at $(Get-BranchSha $Branch), the 2048 network; blend ${Blend}: new score = ${Blend}% teacher + $(100 - $Blend)% old)",
        "Started $(& $fmt $started); finished $(& $fmt $finished) ($([Math]::Round(($finished - $started).TotalMinutes)) minutes); $positions positions written in this run; $freeAfter GB free afterwards",
        "Per part (mean_abs_diff: how far the teacher's score is from the old one on average, in the data's units; correlation: how alike they are, 1 = the same; opposite: positions where they disagree about who is better by more than 100):"
    ) + $report
    if ($DryRun) {
        Remove-Item -LiteralPath $toDir -Recurse -Force
        $summary += "The dry-run folder was removed again; nothing is left behind."
    }
    $resultsDir = Get-OutDir "results"
    $file = if ($DryRun) { "rescore-dry-$stamp.txt" } else { "rescore-$stamp.txt" }
    Set-Content -Path (Join-Path $resultsDir $file) -Value ($summary -join "`n")
    if ($env:TRINITY_RESULTS_DIR) {
        Publish-ToResultsRepo "Teacher-student: $title" @{ "nets/$file" = ($summary -join "`n") }
    }
    Write-Host ""
    Write-Host "---------------- copy from here ----------------" -ForegroundColor Cyan
    $summary | ForEach-Object { Write-Host $_ }
    Write-Host "---------------- to here ----------------" -ForegroundColor Cyan
    Write-Good "Done. (Also saved in sprt\coder2\results\$file.)"
} catch {
    Write-UnexpectedError $_
    exit 1
} finally {
    Stop-KeepAwake $keepAwake
}
