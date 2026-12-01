# Install (or reinstall) the Trinity job runner on this machine. Ayman runs
# it as administrator by double-clicking runner\Install-Runner.bat. It:
#  1. creates the standard account trinity-runner (password random, never
#     shown, account hidden from the sign-in screen);
#  2. makes C:\Trinity read-only for that account and removes the write
#     access every signed-in account gets by default on folders under C:\;
#  3. creates C:\TrinityRunner: the installed runner (read-only for the
#     account), its own folders (state, repo), and a secret folder for the
#     GitHub key that only the account and Ayman can read;
#  4. stores the trinity-results key Ayman copies (read from the clipboard,
#     checked with GitHub, never shown);
#  5. lets it log on as a batch job, registers the runner to start at boot,
#     starts the idle beacon in Ayman's account (beacon.ps1: the time of his
#     last keyboard or mouse use, for the runner to read),
#     sets Sleep to Never (12 and 14 November; wake timers at 11 pm and 6
#     am stay as a fallback), and stops automatic update restarts.
# Rerunning it is safe: it updates the installed copy and keeps the key.

param(
    [string]$Owner = "",                 # Ayman's account (passed when the script elevates itself)
    [string]$Repo = "C:\Trinity",
    [string]$RunnerDir = "C:\TrinityRunner"
)

$ErrorActionPreference = "Stop"
$Account = "trinity-runner"
$TaskName = "Trinity Runner"

$principal = [Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()
if (-not $principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    $me = "$env:USERDOMAIN\$env:USERNAME"
    Start-Process powershell.exe -Verb RunAs -ArgumentList "-NoProfile -ExecutionPolicy Bypass -File `"$PSCommandPath`" -Owner `"$me`""
    exit
}
if (-not $Owner) { $Owner = "$env:USERDOMAIN\$env:USERNAME" }

function Step([string]$Text) { Write-Host ""; Write-Host "==> $Text" -ForegroundColor Cyan }
function Run-Icacls([string[]]$IcaclsArgs) {
    & icacls.exe @IcaclsArgs /C /Q | Out-Null
    if ($LASTEXITCODE -ne 0) { throw "icacls $($IcaclsArgs -join ' ') failed (exit code $LASTEXITCODE)" }
}

# Add or remove an account in the "Log on as a batch job" right, which a
# task that runs whether or not anyone is signed in needs.
function Set-BatchLogon([string]$Sid, [bool]$Allow) {
    $tmp = Join-Path $env:TEMP "trinity-rights"
    Remove-Item -LiteralPath $tmp -Recurse -Force -ErrorAction SilentlyContinue
    New-Item -ItemType Directory -Force -Path $tmp | Out-Null
    & secedit.exe /export /cfg "$tmp\now.inf" /areas USER_RIGHTS | Out-Null
    $line = (Get-Content -LiteralPath "$tmp\now.inf" | Where-Object { $_ -match '^SeBatchLogonRight\s*=' }) -replace '^SeBatchLogonRight\s*=\s*', ''
    $list = @("$line" -split ',' | ForEach-Object { $_.Trim() } | Where-Object { $_ -and $_ -ne "*$Sid" })
    if ($Allow) { $list += "*$Sid" }
    Set-Content -LiteralPath "$tmp\new.inf" -Encoding Unicode -Value @("[Unicode]", "Unicode=yes", "[Version]", 'signature="$CHICAGO$"', "Revision=1",
        "[Privilege Rights]", "SeBatchLogonRight = $($list -join ',')")
    & secedit.exe /configure /db "$tmp\new.sdb" /cfg "$tmp\new.inf" /areas USER_RIGHTS /quiet | Out-Null
    $code = $LASTEXITCODE
    Remove-Item -LiteralPath $tmp -Recurse -Force -ErrorAction SilentlyContinue
    if ($code -ne 0) { throw "secedit could not change the batch logon right (exit code $code)" }
}

try {
    Write-Host "Installing the Trinity job runner. Ayman's account: $Owner" -ForegroundColor Green
    if (-not (Test-Path -LiteralPath (Join-Path $Repo "runner\runner.ps1"))) { throw "$Repo\runner\runner.ps1 not found. Update C:\Trinity first (any .bat does it)." }

    Step "Which machine is this?"
    $machine = ""
    while ($machine -notin @("pc", "laptop")) { $machine = (Read-Host "Type pc or laptop and press Enter").Trim().ToLower() }

    Step "Account $Account"
    Add-Type -AssemblyName System.Web
    $password = [System.Web.Security.Membership]::GeneratePassword(32, 6)
    $secure = ConvertTo-SecureString $password -AsPlainText -Force
    if (Get-LocalUser -Name $Account -ErrorAction SilentlyContinue) {
        Set-LocalUser -Name $Account -Password $secure
        Write-Host "Exists; new random password set."
    } else {
        New-LocalUser -Name $Account -Password $secure -PasswordNeverExpires -UserMayNotChangePassword `
            -Description "Runs Trinity jobs (standard account, no admin)" | Out-Null
        Add-LocalGroupMember -Group (Get-LocalGroup -SID "S-1-5-32-545").Name -Member $Account   # Users
        Write-Host "Created (standard account)."
    }
    Set-BatchLogon (Get-LocalUser -Name $Account).SID.Value $true
    Write-Host "Allowed to run as a background task (log on as a batch job)."
    $hide = "HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon\SpecialAccounts\UserList"
    New-Item -Path $hide -Force | Out-Null
    New-ItemProperty -Path $hide -Name $Account -Value 0 -PropertyType DWord -Force | Out-Null

    Step "Making $Repo read-only for $Account (this can take a few minutes on a big folder)"
    Run-Icacls @($Repo, "/inheritance:d")
    Run-Icacls @($Repo, "/remove:g", "*S-1-5-11")                      # Authenticated Users: drop the default write access
    Run-Icacls @($Repo, "/grant", "*S-1-5-32-545:(OI)(CI)RX")          # Users: read
    Run-Icacls @($Repo, "/grant", "${Owner}:(OI)(CI)F", "/grant", "*S-1-5-32-544:(OI)(CI)F", "/grant", "*S-1-5-18:(OI)(CI)F")
    # The wall: no write, delete or permission change, set on C:\Trinity and
    # on any subfolder that does not inherit from it (one moved in from elsewhere).
    # The deny entry must not contain SYNCHRONIZE: Windows asks for it on every
    # file open, so denying it stops every read (the opponents' "access denied"
    # of 21 October, the training data and the tablebases until 29 October).
    # icacls adds SYNCHRONIZE to every entry it writes, even with the rights
    # listed one by one (checked on the PC, 29 October), so the entry is set
    # with .NET, which leaves SYNCHRONIZE out of deny entries. Old deny
    # entries (here and on any subfolder) are removed first.
    $ErrorActionPreference = "Continue"     # icacls reports single failures on stderr
    $out = @(& icacls.exe $Repo /remove:d $Account /T /C /Q 2>&1 | ForEach-Object { "$_" })
    if ($LASTEXITCODE -ne 0) { Write-Host "Some files could not be changed: $($out[-1])" -ForegroundColor Yellow }
    $ErrorActionPreference = "Stop"
    $rights = [Security.AccessControl.FileSystemRights]"WriteData, AppendData, WriteExtendedAttributes, WriteAttributes, DeleteSubdirectoriesAndFiles, Delete, ChangePermissions, TakeOwnership"
    $wall = New-Object Security.AccessControl.FileSystemAccessRule($Account, $rights, "ContainerInherit, ObjectInherit", "None", "Deny")
    $notInheriting = @(Get-ChildItem -LiteralPath $Repo -Directory -Recurse -Force -ErrorAction SilentlyContinue |
        Where-Object { (Get-Acl -LiteralPath $_.FullName).AreAccessRulesProtected })
    foreach ($dir in @((Get-Item -LiteralPath $Repo)) + $notInheriting) {
        $acl = Get-Acl -LiteralPath $dir.FullName
        $acl.AddAccessRule($wall)
        Set-Acl -LiteralPath $dir.FullName -AclObject $acl
    }
    if ($notInheriting.Count) { Write-Host "Write block also set on $($notInheriting.Count) folder(s) that do not inherit from $Repo." }
    $deny = @((Get-Acl -LiteralPath $Repo).Access | Where-Object { $_.AccessControlType -eq "Deny" -and "$($_.IdentityReference)" -like "*\$Account" })
    if ($deny.Count -ne 1 -or ($deny[0].FileSystemRights -band [Security.AccessControl.FileSystemRights]::Synchronize)) {
        throw "The write block on $Repo is not as expected: $($deny | ForEach-Object { $_.FileSystemRights })"
    }
    Write-Host "Write block set (reads allowed): $($deny[0].FileSystemRights)"
    $ErrorActionPreference = "Continue"
    # Folders the runner copies from may have their own permissions (a folder
    # moved in from elsewhere keeps them): give the runner read access there.
    foreach ($sub in @("sprt\opponents", "data", "checkpoints", "syzygy", "sprt\coder2\data")) {
        $p = Join-Path $Repo $sub
        if (Test-Path -LiteralPath $p) { & icacls.exe $p /grant "${Account}:(OI)(CI)RX" /T /C /Q 2>&1 | Out-Null }
    }
    $ErrorActionPreference = "Stop"

    Step "Folder $RunnerDir"
    foreach ($d in @($RunnerDir, "$RunnerDir\state", "$RunnerDir\repo", "$RunnerDir\secret", "$RunnerDir\beacon")) { New-Item -ItemType Directory -Force -Path $d | Out-Null }
    Run-Icacls @($RunnerDir, "/inheritance:r", "/grant", "*S-1-5-32-544:(OI)(CI)F", "/grant", "*S-1-5-18:(OI)(CI)F",
        "/grant", "${Owner}:(OI)(CI)M", "/grant", "${Account}:(OI)(CI)RX")
    Run-Icacls @("$RunnerDir\state", "/grant", "${Account}:(OI)(CI)M")
    Run-Icacls @("$RunnerDir\repo", "/grant", "${Account}:(OI)(CI)M")
    Run-Icacls @("$RunnerDir\secret", "/inheritance:r", "/grant", "*S-1-5-32-544:(OI)(CI)F", "/grant", "*S-1-5-18:(OI)(CI)F",
        "/grant", "${Owner}:(OI)(CI)F", "/grant", "${Account}:(OI)(CI)R")
    foreach ($f in @("runner.ps1", "Approve-Scripts.ps1", "beacon.ps1", "Power-History.ps1")) { Copy-Item -LiteralPath (Join-Path $Repo "runner\$f") -Destination $RunnerDir -Force }
    # Calibration opponents (Ayman's .exe files in sprt\opponents): the runner
    # account could not read that folder (21 October, "access denied"), so the
    # installer, an administrator, copies them to $RunnerDir\opponents (read-only
    # for the runner), with a list of their fingerprints. The runner refreshes
    # its working copies from there. After changing an opponent, reinstall.
    $oppSrc = Join-Path $Repo "sprt\opponents"
    $oppDst = "$RunnerDir\opponents"
    if (Test-Path -LiteralPath $oppSrc) {
        New-Item -ItemType Directory -Force -Path $oppDst | Out-Null
        $opps = @(Get-ChildItem -LiteralPath $oppSrc -Filter "*.exe" -File)
        $manifest = @("# Copied by Install-Runner on $(Get-Date -Format 'yyyy-MM-dd HH:mm') from $oppSrc")
        foreach ($o in $opps) {
            Copy-Item -LiteralPath $o.FullName -Destination $oppDst -Force
            $manifest += "$($o.Name) $((Get-FileHash -LiteralPath $o.FullName -Algorithm SHA256).Hash)"
        }
        Set-Content -LiteralPath "$oppDst\copied.txt" -Value $manifest
        Write-Host "Calibration opponents copied for the runner: $(($opps | ForEach-Object { $_.Name }) -join ', ')"
    } else {
        Write-Host "No calibration opponents found in $oppSrc." -ForegroundColor Yellow
    }
    Set-Content -LiteralPath "$RunnerDir\machine.txt" -Value $machine
    $ps = "%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe"
    Set-Content -LiteralPath "$RunnerDir\Approve-Scripts.bat" -Value "@echo off`r`n`"$ps`" -NoProfile -ExecutionPolicy Bypass -File `"$RunnerDir\Approve-Scripts.ps1`"`r`npause"
    Set-Content -LiteralPath "$RunnerDir\Stop-Runner.bat" -Value "@echo off`r`necho stop> `"$RunnerDir\STOP`"`r`necho The runner will start no new job. (A job already running finishes.)`r`npause"
    Set-Content -LiteralPath "$RunnerDir\Start-Runner.bat" -Value "@echo off`r`nif exist `"$RunnerDir\STOP`" del `"$RunnerDir\STOP`"`r`necho The runner will take jobs again within 5 minutes.`r`npause"
    # "Trinity Away" (owner, 12 November): jobs may start 5 minutes after the
    # click instead of 30 (runner.ps1, Test-Away). The window closes itself,
    # so no key press counts as coming back.
    Set-Content -LiteralPath "$RunnerDir\Away.bat" -Value "@echo off`r`necho away> `"$RunnerDir\beacon\away.txt`"`r`necho Away: the runner may start a job in about 5 to 10 minutes.`r`necho Touching the keyboard or mouse from now on cancels this. This window closes by itself.`r`ntimeout /t 15 /nobreak >nul"
    # Which runner is installed (advisor, 16 November: a reinstall from an
    # old folder was not visible), shown first by Runner-Status.
    $repoCommit = (& git -c safe.directory=* -C $Repo rev-parse --short=10 HEAD 2>$null) -join ""
    $runnerCommit = (& git -c safe.directory=* -C $Repo log -1 --format=%h -- runner/runner.ps1 2>$null) -join ""
    Set-Content -LiteralPath "$RunnerDir\version.txt" -Value "Runner installed $(Get-Date -Format 'yyyy-MM-dd HH:mm') from C:\Trinity at commit $repoCommit (runner.ps1 last changed in $runnerCommit)"
    # Runner-Status: the installed version, the power plan's real sleep and
    # hibernate settings (not the Settings page), then the runner's log.
    $statusPs = @(
        "Get-Content -LiteralPath '$RunnerDir\version.txt' -ErrorAction SilentlyContinue",
        "foreach (`$s in @(@('STANDBYIDLE', 'Sleep'), @('HIBERNATEIDLE', 'Hibernate'))) {",
        "    `$v = ((& powercfg.exe /query SCHEME_CURRENT SUB_SLEEP `$s[0]) -match 'Current AC Power Setting Index') -replace '.*:\s*', ''",
        "    `$m = [Convert]::ToInt32(`"`$v`".Trim(), 16) / 60",
        "    Write-Host (`"{0} when plugged in: {1}`" -f `$s[1], `$(if (`$m -eq 0) { 'Never' } else { `"after `$m minutes`" }))",
        "}",
        "Get-Content -LiteralPath '$RunnerDir\state\runner.log' -Tail 25"
    )
    Set-Content -LiteralPath "$RunnerDir\Runner-Status.ps1" -Value $statusPs
    Set-Content -LiteralPath "$RunnerDir\Runner-Status.bat" -Value "@echo off`r`n`"$ps`" -NoProfile -ExecutionPolicy Bypass -File `"$RunnerDir\Runner-Status.ps1`"`r`npause"
    # Power-History (1 December): when and how the PC slept, was shut down or
    # stopped without warning, from Windows' System log (read only).
    Set-Content -LiteralPath "$RunnerDir\Power-History.bat" -Value "@echo off`r`n`"$ps`" -NoProfile -ExecutionPolicy Bypass -File `"$RunnerDir\Power-History.ps1`"`r`npause"
    $desktop = [Environment]::GetFolderPath("Desktop")
    if ("$env:USERDOMAIN\$env:USERNAME" -eq $Owner -and (Test-Path $desktop)) {
        foreach ($b in @("Approve-Scripts", "Stop-Runner", "Start-Runner", "Runner-Status", "Away", "Power-History")) { Copy-Item "$RunnerDir\$b.bat" (Join-Path $desktop "Trinity $b.bat") -Force }
        Write-Host "Shortcuts placed on the desktop: Trinity Approve-Scripts, Trinity Stop-Runner, Trinity Start-Runner, Trinity Runner-Status, Trinity Away, Trinity Power-History."
    } else {
        Write-Host "The six .bat shortcuts are in $RunnerDir."
    }

    Step "GitHub key for trinity-results"
    $creds = "$RunnerDir\secret\git-credentials"
    $keep = (Test-Path -LiteralPath $creds) -and ((Read-Host "A key is already stored. Press Enter to keep it, or type N to paste a new one").Trim().ToUpper() -ne "N")
    if (-not $keep) {
        # Read the key from the clipboard: pasting into a hidden prompt proved unreliable.
        $token = ""
        for ($try = 1; $try -le 3 -and -not $token; $try++) {
            Read-Host "In the browser, click the copy button next to the key, then come back here and press Enter" | Out-Null
            $clip = "$(Get-Clipboard -Raw)".Trim()
            if ($clip -match '^(github_pat_|ghp_)[A-Za-z0-9_]{30,}$') { $token = $clip }
            else { Write-Host "The clipboard does not hold a GitHub key (it holds $($clip.Length) characters). Copy it again." -ForegroundColor Yellow }
        }
        if (-not $token) { throw "No GitHub key found on the clipboard." }
        Set-Clipboard -Value " "
        [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
        try {
            $r = Invoke-RestMethod -Uri "https://api.github.com/repos/ayman803/trinity-results" -Headers @{ Authorization = "Bearer $token"; "User-Agent" = "trinity-runner" }
        } catch { throw "GitHub did not accept the key ($($_.Exception.Message))." }
        if ($r.permissions -and $r.permissions.push -eq $false) { throw "The key works but cannot write to trinity-results. Check that Contents is set to Read and write." }
        [IO.File]::WriteAllText($creds, "https://x-access-token:$token@github.com`n")
        $token = $null; $clip = $null
        Write-Host "Checked with GitHub and stored (readable only by $Account and you)."
    }

    Step "Start at boot, sleep only when idle, wake at 11 pm and 6 am, no automatic restarts"
    # Remember the current settings once, so Uninstall-Runner can put them back.
    $saved = "$RunnerDir\settings-before-install.txt"   # not in state: the runner can write there, and the uninstaller reads this as administrator
    if (-not (Test-Path -LiteralPath $saved)) { try {
        $sleepAc = ((& powercfg.exe /query SCHEME_CURRENT SUB_SLEEP STANDBYIDLE) -match "Current AC Power Setting Index") -replace ".*:\s*", ""
        $hibAc = ((& powercfg.exe /query SCHEME_CURRENT SUB_SLEEP HIBERNATEIDLE) -match "Current AC Power Setting Index") -replace ".*:\s*", ""
        $auOld = (Get-ItemProperty "HKLM:\SOFTWARE\Policies\Microsoft\Windows\WindowsUpdate\AU" -Name NoAutoRebootWithLoggedOnUsers -ErrorAction SilentlyContinue).NoAutoRebootWithLoggedOnUsers
        $uxOld = Get-ItemProperty "HKLM:\SOFTWARE\Microsoft\WindowsUpdate\UX\Settings" -ErrorAction SilentlyContinue
        Set-Content -LiteralPath $saved -Value @(
            "sleep_ac_seconds=$([Convert]::ToInt32("$sleepAc".Trim(), 16))",
            "hibernate_ac_seconds=$([Convert]::ToInt32("$hibAc".Trim(), 16))",
            "no_auto_reboot=$auOld",
            "active_hours_start=$($uxOld.ActiveHoursStart)",
            "active_hours_end=$($uxOld.ActiveHoursEnd)")
    } catch { Write-Host "Could not read the current sleep settings; the uninstaller will leave them as they are." -ForegroundColor Yellow } }
    # Added later (wake timers): remembered separately so older installs get it too.
    if ((Test-Path -LiteralPath $saved) -and -not (Select-String -LiteralPath $saved -Pattern '^rtcwake_ac=' -Quiet)) { try {
        $wakeAc = ((& powercfg.exe /query SCHEME_CURRENT SUB_SLEEP RTCWAKE) -match "Current AC Power Setting Index") -replace ".*:\s*", ""
        Add-Content -LiteralPath $saved -Value "rtcwake_ac=$([Convert]::ToInt32("$wakeAc".Trim(), 16))"
    } catch { } }
    $action = New-ScheduledTaskAction -Execute "$env:SystemRoot\System32\WindowsPowerShell\v1.0\powershell.exe" `
        -Argument "-NoProfile -NonInteractive -ExecutionPolicy Bypass -File `"$RunnerDir\runner.ps1`""
    $trigger = New-ScheduledTaskTrigger -AtStartup
    $settings = New-ScheduledTaskSettingsSet -ExecutionTimeLimit ([TimeSpan]::Zero) -RestartCount 999 -RestartInterval (New-TimeSpan -Minutes 5) `
        -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -Priority 4
    Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger -Settings $settings `
        -User $Account -Password $password -RunLevel Limited -Force | Out-Null
    $password = $null
    # Never sleep (Ayman's choice, 12 November; advisor, 14 November): the PC
    # slept through the 9 pm start and both wake timers on 13 November, so
    # the timers are not relied on any more. Never hibernate either; wake
    # timers stay allowed (harmless). The screen may still turn off.
    & powercfg.exe /change standby-timeout-ac 0
    $standbyNow = ((& powercfg.exe /query SCHEME_CURRENT SUB_SLEEP STANDBYIDLE) -match "Current AC Power Setting Index") -replace ".*:\s*", ""
    if ("$standbyNow".Trim() -eq "0x00000000") { Write-Host "Sleep: Never (set by the installer)." -ForegroundColor Green }
    else { Write-Host "Sleep could not be set to Never (it reads $standbyNow). Set it by hand: Settings, System, Power & sleep, Sleep: Never." -ForegroundColor Yellow }
    & powercfg.exe /change hibernate-timeout-ac 0
    & powercfg.exe /setacvalueindex SCHEME_CURRENT SUB_SLEEP RTCWAKE 1
    & powercfg.exe /setactive SCHEME_CURRENT
    # Wake the PC at 11 pm and 6 am and hold it awake 3 minutes so the runner
    # can check the queue (a fallback only: Sleep is Never). Runs as
    # SYSTEM, with the command written here: it reads no file the runner can change.
    $hold = 'Add-Type -Namespace W -Name P -MemberDefinition ''[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);''; [W.P]::SetThreadExecutionState([uint32]2147483649) | Out-Null; Start-Sleep -Seconds 180'
    $encoded = [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($hold))
    $wakeAction = New-ScheduledTaskAction -Execute "$env:SystemRoot\System32\WindowsPowerShell\v1.0\powershell.exe" `
        -Argument "-NoProfile -NonInteractive -WindowStyle Hidden -EncodedCommand $encoded"
    $wakeTriggers = @((New-ScheduledTaskTrigger -Daily -At "11:00 PM"), (New-ScheduledTaskTrigger -Daily -At "6:00 AM"))
    $wakeSettings = New-ScheduledTaskSettingsSet -WakeToRun -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Minutes 10)
    Register-ScheduledTask -TaskName "Trinity Runner Wake" -Action $wakeAction -Trigger $wakeTriggers -Settings $wakeSettings `
        -User "SYSTEM" -RunLevel Highest -Force | Out-Null
    $au = "HKLM:\SOFTWARE\Policies\Microsoft\Windows\WindowsUpdate\AU"
    New-Item -Path $au -Force | Out-Null
    New-ItemProperty -Path $au -Name "NoAutoRebootWithLoggedOnUsers" -Value 1 -PropertyType DWord -Force | Out-Null
    $ux = "HKLM:\SOFTWARE\Microsoft\WindowsUpdate\UX\Settings"
    New-Item -Path $ux -Force | Out-Null
    New-ItemProperty -Path $ux -Name "ActiveHoursStart" -Value 6 -PropertyType DWord -Force | Out-Null
    New-ItemProperty -Path $ux -Name "ActiveHoursEnd" -Value 0 -PropertyType DWord -Force | Out-Null
    Stop-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue
    # Also stop anything the old runner left running (a job, git).
    Get-Process -IncludeUserName -ErrorAction SilentlyContinue | Where-Object { $_.UserName -like "*\$Account" } | Stop-Process -Force -ErrorAction SilentlyContinue
    Start-ScheduledTask -TaskName $TaskName

    # The idle beacon: runs in Ayman's own account from his sign-in and writes
    # the time of his last keyboard or mouse use into $RunnerDir\beacon (his
    # to write, the runner's only to read). It reads only beacon.ps1 in
    # $RunnerDir, which the runner account cannot change.
    $beaconAction = New-ScheduledTaskAction -Execute "$env:SystemRoot\System32\WindowsPowerShell\v1.0\powershell.exe" `
        -Argument "-NoProfile -NonInteractive -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$RunnerDir\beacon.ps1`""
    $beaconTrigger = New-ScheduledTaskTrigger -AtLogOn -User $Owner
    $beaconPrincipal = New-ScheduledTaskPrincipal -UserId $Owner -LogonType Interactive -RunLevel Limited
    $beaconSettings = New-ScheduledTaskSettingsSet -ExecutionTimeLimit ([TimeSpan]::Zero) -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew
    Register-ScheduledTask -TaskName "Trinity Idle Beacon" -Action $beaconAction -Trigger $beaconTrigger -Principal $beaconPrincipal `
        -Settings $beaconSettings -Force | Out-Null
    Stop-ScheduledTask -TaskName "Trinity Idle Beacon" -ErrorAction SilentlyContinue
    Start-ScheduledTask -TaskName "Trinity Idle Beacon"

    Write-Host "Checking that the runner starts (20 seconds)..."
    Start-Sleep -Seconds 20
    $info = Get-ScheduledTaskInfo -TaskName $TaskName
    Write-Host ("Task: {0}; last result 0x{1:X8}" -f (Get-ScheduledTask -TaskName $TaskName).State, $info.LastTaskResult)
    $log = "$RunnerDir\state\runner.log"
    if (Test-Path -LiteralPath $log) { Get-Content -LiteralPath $log -Tail 5 }
    else { throw "The runner did not start (no log). Send Claude a screenshot of this window." }
    $beaconFile = "$RunnerDir\beacon\last-input.txt"
    if (Test-Path -LiteralPath $beaconFile) { Write-Host "Idle beacon: $(Get-Content -LiteralPath $beaconFile) (last keyboard or mouse use, written; UTC)" }
    else { Write-Host "Idle beacon: no file yet. Send Claude a screenshot of this window." -ForegroundColor Yellow }
    Write-Host ""
    Write-Host "INSTALLED on '$machine'. The runner is running as $Account." -ForegroundColor Green
    Write-Host "It runs nothing until you approve the scripts: double-click 'Trinity Approve-Scripts' on the desktop." -ForegroundColor Green
    Write-Host "Keep your own account signed in (locking the screen is fine): Windows only holds back update restarts while someone is signed in." -ForegroundColor Yellow
    Write-Host "Sleep (from 30 November): when Trinity has nothing it can start and the PC has not been used for 30 minutes, the runner puts it to sleep, day or night, and sets a timer to wake it for the next job. Press any key to wake it." -ForegroundColor Green
} catch {
    Write-Host "PROBLEM: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host "Send Claude a screenshot of this window." -ForegroundColor Yellow
}
Read-Host "Press Enter to close"
