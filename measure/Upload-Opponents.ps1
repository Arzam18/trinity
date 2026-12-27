# Puts Ayman's own copies of the five rated engines' programs into a PRIVATE
# repository of his own on GitHub, so that the pool test
# (.github/workflows/pool.yml) can play against the very programs the PC
# uses (Ayman, 23 December 2026, "Yes to all four", question 3; the
# advisor's note of 8:00 am). Run by Ayman himself: double-click
# 21-Upload-Opponents.bat. The job runner never runs this.
#
# What it does, and nothing else:
#   1. checks that the five programs are in sprt\opponents;
#   2. refuses to go on if the repository can be read by anyone (it must be
#      private: other people's programs are not ours to hand out);
#   3. copies the five files into a working folder inside sprt, and saves
#      them as one fresh version in <owner>/<repository> on GitHub;
#   4. removes its working folder again.
# It downloads nothing and changes nothing else on the PC.
#
# New engines (27 December 2026, "how we measure", steps 2 and 3; Ayman's yes
# to about eight downloads): if the folder sprt\new-engines is there, the
# programs in it go along, in a folder of the same name. A .zip is opened
# here and only its programs and data files are taken: files of source code
# are left out, and a .zip without any program in it (the "Source code" file
# of a release page) is refused by name. A .7z is saved as it is. Which
# engine and version each file is, is checked on GitHub's machine
# (.github/workflows/new-engines.yml), not here.

param(
    [string]$Owner = "ayman803",
    [string]$Repository = "trinity-opponents"
)

$ErrorActionPreference = "Stop"
. (Join-Path (Join-Path (Join-Path $PSScriptRoot "..") "scripts") "common.ps1")

$script:Need = @("akimbo-1.0.0.exe", "Patricia.exe", "Bread.exe", "Prune.exe", "Hobbes.exe")

# The five files, each with its size and fingerprint; stops if one is
# missing or too large for GitHub.
function Show-Programs([string]$Source) {
    foreach ($f in $script:Need) {
        $path = Join-Path $Source $f
        if (-not (Test-Path -LiteralPath $path)) { Stop-WithMessage "$path is missing. All five are needed: $($script:Need -join ', ')." }
        $mb = [Math]::Round((Get-Item -LiteralPath $path).Length / 1MB, 1)
        $print = (Get-FileHash -Algorithm SHA256 -LiteralPath $path).Hash.Substring(0, 16)
        Write-Host ("  {0,-18} {1,6} MB   fingerprint {2}" -f $f, $mb, $print)
        if ($mb -gt 95) { Stop-WithMessage "$f is $mb MB; GitHub takes files up to 100 MB this way. Send Claude a screenshot of this window." }
    }
}

# Files of source code are never taken along (originality rule).
$script:SourceCode = '(\.(c|cc|cpp|cxx|h|hh|hpp|hxx|inl|rs|go|java|cs|py|cu|cuh|asm|s|zig|nim|swift|kt|pas|d|sh|cmake|toml|vcxproj|sln)|(^|/)(makefile|cmakelists\.txt)[^/]*)$'

# The new engines' files, put into the folder $Tree\new-engines. Returns how
# many programs or archives were taken; problems are named, and the rest
# still goes along.
function Add-NewEngines([string]$Folder, [string]$Tree) {
    $taken = 0
    if (-not (Test-Path -LiteralPath $Folder)) { Write-Host "  No folder ${Folder}: only the five usual programs."; return 0 }
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    $out = Join-Path $Tree "new-engines"
    New-Item -ItemType Directory -Force -Path $out | Out-Null
    foreach ($f in @(Get-ChildItem -LiteralPath $Folder -Recurse -File | Sort-Object FullName)) {
        $name = $f.Name
        if ($name -match $script:SourceCode) { Write-Host "  left out (not a program): $name"; continue }
        if ($f.Extension -eq ".zip") {
            $zip = [System.IO.Compression.ZipFile]::OpenRead($f.FullName)
            try {
                $entries = @($zip.Entries | Where-Object { $_.Name })
                if (-not @($entries | Where-Object { $_.Name -match '\.exe$' }).Count) {
                    Write-Warn "$name has no Windows program in it (probably the 'Source code' or the Linux file). Not taken."
                    continue
                }
                $sub = Join-Path $out $f.BaseName
                foreach ($e in $entries) {
                    $inside = $e.FullName -replace '\\', '/'
                    if ($inside -match $script:SourceCode -or $inside -match '(^|/)\.\.(/|$)' -or $inside -match '^/|:') { continue }
                    $to = Join-Path $sub $inside
                    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $to) | Out-Null
                    [System.IO.Compression.ZipFileExtensions]::ExtractToFile($e, $to, $true)
                }
            } finally { $zip.Dispose() }
        } else {
            Copy-Item -LiteralPath $f.FullName -Destination (Join-Path $out $name) -Force
        }
        Write-Host ("  {0,-44} {1,6} MB" -f $name, [Math]::Round($f.Length / 1MB, 1))
        if ($f.Extension -match '^\.(zip|7z|exe)$') { $taken++ }
    }
    foreach ($f in @(Get-ChildItem -LiteralPath $out -Recurse -File)) {
        if ($f.Length -gt 95MB) { Stop-WithMessage "$($f.Name) is $([Math]::Round($f.Length / 1MB, 1)) MB; GitHub takes files up to 100 MB this way. Nothing was saved. Send Claude a screenshot of this window." }
    }
    return $taken
}

# Does the repository answer someone who has not logged in? Only a public
# one does.
function Test-ReadableWithoutLogin([string]$Address) {
    $old = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    $env:GIT_TERMINAL_PROMPT = "0"
    $env:GCM_INTERACTIVE = "never"
    try {
        & git -c credential.helper= ls-remote $Address 2>$null | Out-Null
        return ($LASTEXITCODE -eq 0)
    } finally {
        $ErrorActionPreference = $old
        Remove-Item Env:GIT_TERMINAL_PROMPT -ErrorAction SilentlyContinue
        Remove-Item Env:GCM_INTERACTIVE -ErrorAction SilentlyContinue
    }
}

# One fresh version holding the five files and a note; $true if GitHub took it.
function Save-Programs([string]$Source, [string]$Tree, [string]$Address, [string]$NewFolder) {
    if (Test-Path -LiteralPath $Tree) { Remove-Item -Recurse -Force -LiteralPath $Tree }
    New-Item -ItemType Directory -Force -Path $Tree | Out-Null
    foreach ($f in $script:Need) { Copy-Item -LiteralPath (Join-Path $Source $f) -Destination $Tree }
    $script:NewTaken = [int](Add-NewEngines $NewFolder $Tree)
    Set-Content -LiteralPath (Join-Path $Tree "README.txt") -Encoding ASCII -Value @(
        "Ayman's own copies of chess engines' programs, the opponents Trinity is measured against.",
        "Private: these are other people's programs and are not handed on.",
        "Saved by measure/Upload-Opponents.ps1 of the trinity repository."
    )
    Invoke-Native git @("-C", $Tree, "init", "-q")
    Invoke-Native git @("-C", $Tree, "-c", "core.autocrlf=false", "add", "-f", ".")
    Invoke-Native git ($script:CommitIdentity + @("-C", $Tree, "commit", "-q", "-m", "The opponents' programs ($(Get-Date -Format 'yyyy-MM-dd'))"))
    $old = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    try {
        & git -C $Tree push --force $Address HEAD:refs/heads/main 2>&1 | ForEach-Object { "$_" } | Out-Host
        return ($LASTEXITCODE -eq 0)
    } finally {
        $ErrorActionPreference = $old
    }
}

# Dot-sourced by a test: only the functions are wanted.
if ($MyInvocation.InvocationName -eq ".") { return }

$source = Join-Path $script:Work "opponents"
$address = "https://github.com/$Owner/$Repository.git"
$tree = Join-Path $script:Work "upload-opponents"
try {
    Write-Step "The five programs on this PC"
    Show-Programs $source

    Write-Step "Checking that $Owner/$Repository is private"
    if (Test-ReadableWithoutLogin $address) {
        Stop-WithMessage "$Owner/$Repository can be read by anyone (it is public). Nothing was saved. Make it private first, or send Claude a screenshot of this window."
    }
    Write-Host "  It does not answer without a login: good."

    Write-Step "Saving the programs in $Owner/$Repository"
    if (-not (Save-Programs $source $tree $address (Join-Path $script:Work "new-engines"))) {
        Stop-WithMessage "GitHub did not take the files. If the lines above say 'not found', the repository $Repository does not exist yet under $Owner (create it first, as a PRIVATE repository). Otherwise send Claude a screenshot of this window."
    }

    Write-Host ""
    Write-Good "DONE. The five usual programs and $script:NewTaken new file(s) are saved in your private repository $Owner/$Repository."
    Write-Host "Send Claude a screenshot of this window."
} catch {
    if ("$($_.Exception.Message)" -ne "stopped") { Write-UnexpectedError $_ }
    exit 1
} finally {
    if (Test-Path -LiteralPath $tree) { Remove-Item -Recurse -Force -LiteralPath $tree -ErrorAction SilentlyContinue }
}
