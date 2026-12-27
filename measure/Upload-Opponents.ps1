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
function Save-Programs([string]$Source, [string]$Tree, [string]$Address) {
    if (Test-Path -LiteralPath $Tree) { Remove-Item -Recurse -Force -LiteralPath $Tree }
    New-Item -ItemType Directory -Force -Path $Tree | Out-Null
    foreach ($f in $script:Need) { Copy-Item -LiteralPath (Join-Path $Source $f) -Destination $Tree }
    Set-Content -LiteralPath (Join-Path $Tree "README.txt") -Encoding ASCII -Value @(
        "Ayman's own copies of five chess engines' programs, the opponents Trinity is measured against.",
        "Private: these are other people's programs and are not handed on.",
        "Saved by measure/Upload-Opponents.ps1 of the trinity repository."
    )
    Invoke-Native git @("-C", $Tree, "init", "-q")
    Invoke-Native git @("-C", $Tree, "add", ".")
    Invoke-Native git ($script:CommitIdentity + @("-C", $Tree, "commit", "-q", "-m", "The five opponents' programs ($(Get-Date -Format 'yyyy-MM-dd'))"))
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

    Write-Step "Saving the five programs in $Owner/$Repository"
    if (-not (Save-Programs $source $tree $address)) {
        Stop-WithMessage "GitHub did not take the files. If the lines above say 'not found', the repository $Repository does not exist yet under $Owner (create it first, as a PRIVATE repository). Otherwise send Claude a screenshot of this window."
    }

    Write-Host ""
    Write-Good "DONE. The five programs are saved in your private repository $Owner/$Repository."
    Write-Host "Send Claude a screenshot of this window."
} catch {
    if ("$($_.Exception.Message)" -ne "stopped") { Write-UnexpectedError $_ }
    exit 1
} finally {
    if (Test-Path -LiteralPath $tree) { Remove-Item -Recurse -Force -LiteralPath $tree -ErrorAction SilentlyContinue }
}
