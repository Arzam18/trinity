# PC job runner

Status (17 October 2026): rules approved and in CLAUDE.md ("PC job
runner"), which wins where this file differs. Installed on the PC on 17
October; test job 2026-10-18-03 passed (runs as trinity-runner, RTX 3080
visible, C:\Trinity read-only for it, links readable, result published to
trinity-results). Install fixes found on the way: 48-character account
description, key read from the clipboard, batch logon right, safe.directory
for the clone, rustup stderr, and git's credential manager switched off.
Same evening: the PC may now sleep when idle; the wake timer test woke it
at the predicted time (8:28 pm). First real jobs (07-09) failed in the
scripts' housekeeping before any game (fixed, waiting for the next
approval). Next: Phase 3 (a first real job).

## Why

The PC was busy about 40% of the week, waiting on a human loop (script,
double-click, copy, paste). The runner takes the next job from
`runner/queue.txt` and runs it unattended, day and night.

## How it works

- `C:\TrinityRunner\runner.ps1` (installed copy, read-only for the runner
  account) starts at boot as the standard account `trinity-runner`.
- Every 5 minutes: STOP switch? restart pending? under 50 GB free? another
  Trinity program running? If none, it fetches GitHub into its own clone
  `C:\TrinityRunner\repo`, reads the queue from the latest `main`, and
  takes the first job for this machine that has not run.
- It checks out exactly the commit in `C:\TrinityRunner\approved.txt` and
  verifies the fingerprint of everything under `scripts/`, `tools/` and
  `runner/jobs/` at that commit. It runs the job's `.ps1` directly
  (not the .bat) with `-NoUpdate` and `TRINITY_NO_UPDATE=1`, so the code
  cannot change mid-job, and stops it at its time limit or below 30 GB.
- Results: the scripts' publish functions see `TRINITY_RESULTS_DIR` and
  write into a clone of `ayman803/trinity-results`; the runner logs every
  job there (`runner/log/<machine>.txt`, `runner/output/<id>.txt`).
- Cleared scripts (with a results mode): runner/jobs/hello.ps1,
  calibrate, timeuse, forensics, v2check, threads, quantcheck, netloss.
  Training scripts are not cleared yet (they write into the read-only data
  folders); that comes after a clean week, with its own write area.
- `Approve-Scripts` (Ayman's desktop) shows what changed in the scripts
  since the last approval and approves the latest commit with Y.

## What protects Ayman's machine

1. The account: standard user, `C:\Trinity` read-only (installer removes
   the default write access every signed-in account has on folders under
   `C:\` and adds a deny-write rule for `trinity-runner`). It cannot plant
   code where Ayman double-clicks, nor touch checkpoints or data.
2. The pinned, fingerprinted commit: the Session can queue jobs, but a
   changed script runs only after Ayman approves it.
3. The key: writes only to `trinity-results`, so no job can push code to
   `trinity` that a later job would build.
4. Limits: one job at a time, time limits, disk floors, argument pattern,
   STOP switch, no sleep, no automatic update restarts while Ayman is
   signed in, nothing starts while a restart is pending.

Residual risks, stated plainly: engine code built from branches runs
under the runner account (contained by point 1, not prevented); the
GitHub key can change `trinity-results`; Windows may still restart for an
update if nobody is signed in.

## Phase 1: Ayman's steps (about 20 minutes, once per machine)

1. GitHub: create a new public repository `trinity-results` with a README
   (button "New" on github.com, tick "Add a README file").
2. GitHub: Settings > Developer settings > Personal access tokens >
   Fine-grained tokens > Generate new token. Name `trinity-runner`;
   Repository access: Only select repositories > `trinity-results`;
   Permissions > Repository permissions > Contents: Read and write.
   Generate, and copy the key (it is shown once).
3. Check that two-factor sign-in is on for the GitHub account.
4. PC: double-click `C:\Trinity\runner\Install-Runner.bat`, answer Yes to
   the administrator question, type `pc`, copy the key in the browser and press Enter (the installer reads it from the clipboard and checks it with GitHub).
5. Double-click "Trinity Approve-Scripts" on the desktop and type Y.

## Phase 3: tests (harmless first)

1. `runner/jobs/hello.ps1`: account name, tools, GPU visible, and a check
   that C:\Trinity is NOT writable for the runner.
2. A short real job (time use), then a calibration.
3. Training: only after a week without incident, with a write area
   designed for it.

## Sleep when done, at any hour (owner, 30 November 2026)

Until now the runner put the PC to sleep only at night (21:00 to 06:55).
From the next reinstall the same rule holds all day: when no queued job
can start now (or the queue is empty) and there has been no keyboard or
mouse use for 30 minutes, the runner puts the PC to sleep. Never during a
job; never while a job could start within 10 minutes; not with the STOP
switch on, a restart pending or another Trinity program running.
- By day the idle time must be known (the beacon is writing), and the PC
  is left awake while another program asks Windows to stay awake (a
  video, a download): that is Ayman using it without the keyboard. At
  night an unknown idle time still counts, as before.
- Before sleeping the runner sets its own Windows wake timer for the
  next time a queued job could start: 21:00 for a long job that waits
  for the evening, 07:30 for a short or resumable one that no longer
  fits before 06:55. The installed 11 pm and 6 am timers stay.
- A job queued while the PC sleeps is seen at the next wake: that timer,
  11 pm, 6 am, or when Ayman uses the PC. So a short job queued in the
  day on a day Ayman is away waits until 11 pm.
- After a wake by timer the runner holds the PC awake up to 90 seconds
  for the idle beacon's first line, so a job due at that moment starts
  instead of waiting while Windows goes back to sleep.
- "Trinity Away": a job that can start under Away is waited for (5
  minutes without use), not slept through.
- The public log gets a SLEEP line at night, after a job, or when a job
  is waiting (with the wake time); a PC that merely idles to sleep by
  day with an empty queue is logged on the PC only.
Decision logic tested in the cloud with simulated clocks, idle times and
queues (27 cases); the sleep and the timer themselves can only be seen
on the PC.

Correction, 1 December 2026 (Session, after the first night): at 6:52 am
the runner put the PC to sleep two minutes after Ayman had switched it
on. At night an unknown idle time (the beacon silent) counted as idle,
and right after a start nobody has signed in yet, so the beacon is
silent. Now, while the idle time is unknown, the runner does not sleep
the PC in the first 30 minutes after it was switched on or woke
(`$script:StartedAt`, `$script:WokeAt` in Test-SleepNow); after those 30
minutes the night rule is as before, and by day an unknown idle time
never counts as idle. 36 simulated cases pass. Needs a reinstall.

Power-History (same day): `runner/Power-History.ps1`, installed with a
desktop button "Trinity Power-History". It reads Windows' System log
(read only) and lists, for the last four days, when the PC went to
sleep, was shut down (and which program asked), started, or stopped
without warning (Kernel-Power 41, EventLog 6008, a heat shutdown, a
blue-screen restart), and when each of the last five jobs last wrote to
its output file. No user or computer names are shown. Made because two
long jobs were cut off overnight with the PC found off in the morning;
one screenshot tells "switched off" from "crashed".
