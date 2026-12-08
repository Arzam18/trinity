# Working with the owner of this project

The owner is not a programmer and follows instructions step by step on
Windows. Every instruction must be concrete:

- Name the exact button, file, menu item or setting, and say where it is
  on screen (for example "the mark one step left of the knob, labelled
  Recommended").
- Say what they will see when it worked, and what to send back.
- Never leave them to infer a meaning ("normal effort", "the usual way").
  If unsure what their screen shows, ask for a screenshot instead of
  guessing.
- Never guess elapsed time. Check the clock with `date -u` and use the
  times shown in their screenshots. The owner is on US Pacific time.
- Keep replies short so they are easy to follow. Only message results
  that need a decision; batch steps where possible.
- Effort setting: Medium ("Recommended") for routine steps; High only for
  errors or new design work.

## Usage (owner, 20 October 2026)

Ayman manages his own Claude usage. No agent (Session, Scout, the
check-in, the phone summary or the advisor) should hold back, shorten
work, skip checks, or wait in order to save usage. Don't mention usage in
reports. Do the full job: complete predictions, full tests, proper
verification. "Don't ration" doesn't mean "keep busy": no busy work, and
no extra runs that don't help a decision. If a limit is reached, stop
cleanly, leave a note in ESTIMATES.md saying where the work stopped and
what comes next, and carry on when usage is available again. (Rule 5's
schedule, one check-in, one phone summary and Scout, stays as it is; this
rule governs how fully each one works.)

## Machines

- PC: i9-10900KF, RTX 3080, 32 GB, Windows 10, repo at C:\Trinity. Does
  data generation, training (GPU), calibration and SPRT tests.
- Laptop: i7-1355U, 32 GB, Windows 11, repo at C:\Trinity. Runs SPRT
  tests only.

## Standing rules (set by the owner, October 2026)

1. Goal: CCRL top 100 (about 3455) within one year, starting October 2026.
   Stop rule: if it is clearly off track, say so plainly.
   (Owner, 17 November 2026, after CCRL's first rating of release 1.0.0,
   3527 +/- 42 on 100 games, about rank 73, not yet placed:) NEW GOAL:
   CCRL 40/15 top 50 (best-versions list) by October 2027. The top-100
   goal counts as met once 1.0.0's rating is ranked and settled. The
   rating at rank 50 is measured, not assumed: the weekly CCRL check
   records it (and ranks 45 and 55) every week. Report progress as the
   gap between our CCRL-scale estimate and that number. The same stop
   rule applies to the new goal.
2. After every new network, calibrate against rated engines
   (`5-Calibrate.bat`). Keep at least two opponents where Trinity scores
   between 25% and 75%; replace any opponent outside that range.
3. Always distinguish self-play Elo (SPRT vs `main`) from CCRL-scale Elo
   (calibration). Expect self-play gains to shrink against other engines.
4. Log every predicted gain next to the actual result in `ESTIMATES.md`,
   and use that history to calibrate future estimates.
5. Protect credit: no scheduled check-ins or PR watching. Wait for the
   owner to paste results. One exception (owner, 18 October 2026): a daily
   morning check-in (scheduled task "Trinity morning check-in", 6:20 am
   Pacific, in a persistent session with the repository attached) reads
   trinity-results, updates ESTIMATES.md, and queues next jobs only from
   already-approved scripts and already-planned work; a read-only task
   ("Trinity phone summary", 7:43 am since 3 November, after the pace routine) sends the owner a short phone summary. It never merges, never changes scripts that need
   approval, and never starts training or data generation. It also keeps
   the "Weekly count" line (Pace rules, ESTIMATES.md Test queue) current:
   candidates tested and merged this week (owner, 20 October). When it
   queues, a script edited after the last approval is not a reason to
   wait: the runner always runs the approved version, so it is enough that
   the approved version accepts the job's parameters (19 October;
   this overrides the stricter "unchanged since the approved commit" test
   in the check-in's own instructions). The check-in's summary also
   lists the GitHub test results of the last 24 hours (test-results/
   sprt-*.txt in this repository), each as passed, failed or undecided
   against its prediction, and fills them into ESTIMATES.md, not only the
   PC jobs (Scout, 2 November: six GitHub results were missing). Second exception (owner with
   the advisor, 1 November 2026, after the search lane stalled three
   times waiting for a relay): a daily pace routine (scheduled task
   "Trinity pace routine", 7:11 am Pacific, into the main Session)
   continues undecided tests, keeps at least two candidate tests running,
   queues PC chunks and starts waiting network checks, without waiting
   for Ayman. Merges (advisor and Scout, 1 November): it may merge only a
   search, speed or time candidate that passed its planned bounds with 0
   crashes and 0 illegal moves. Confirmed by Ayman in his own words, 1
   November 2026: "Yes: the morning routine may merge search, speed and
   time changes that passed their test." A candidate whose ESTIMATES.md
   row or plan sets an extra merge condition (for example a second time
   control) is merged only when that condition holds too (Scout, 3
   November: tm-floor2 needs its 40/10 test). A network that passes is never
   merged by the routine: its calibration, v2 check and SPSA re-tune come
   first, and the merge waits for Ayman's OK.
6. When Trinity is near top-100 strength, prepare a release for the CCRL
   testers. (Owner, 23 October: 1.0.0 stays with the CCRL tester; newer
   versions are offered only after 1.0.0 is rated and Ayman decides. Do
   not raise it before then.)
7. Before each next step, briefly review the plan as a skeptic: what could
   be wrong with these numbers?
8. Revive rule (owner, 17 October 2026): once the goal is met, or progress
   flattens (no merged gain over several weeks of steady testing), park
   Trinity rather than force big bets, and revive it when a new generation
   of Claude models is available. The revived session starts by reading
   ESTIMATES.md (lessons, parked ideas) and proposes fresh ideas under the
   same rules.

## PC job runner (owner, 17 October 2026; design in docs/runner-design.md)

A runner on the PC (and optionally the laptop) takes jobs from
`runner/queue.txt` on `main` and runs them unattended. Rules, fixed
before any code (with the advisor's and Scout's additions):
1. It runs under a separate standard (non-administrator) Windows account,
   `trinity-runner`, in its own clone `C:\TrinityRunner\repo`. It may
   write only there and in `C:\TrinityRunner\state`. `C:\Trinity`, where
   Ayman runs scripts, is read-only for it (Windows permissions, set by the
   installer, which also removes the default write access every signed-in
   account gets on folders under `C:\`). Big data and checkpoints are
   reached read-only through links in its clone.
2. Approval pins one commit. `C:\TrinityRunner\approved.txt`, written only
   by Ayman with Approve-Scripts (never in GitHub), holds one approved
   commit, the fingerprint of everything under `scripts/`, `tools/` and
   `runner/jobs/` at that commit, and a time limit per script. The runner
   checks out exactly that commit, checks the fingerprint, and runs the
   job's `.ps1` directly with self-update off (`-NoUpdate` and
   TRINITY_NO_UPDATE); newer scripts wait until Ayman approves a newer
   commit. Only the queue itself is read from the latest `main`.
3. Results go to a separate repository, `ayman803/trinity-results`. The
   runner's GitHub key is a fine-grained token for that repository only
   (Contents: read and write), stored outside both repositories; it can
   read the public `trinity` repository but never change it.
4. One job at a time; each job stopped at its time limit; no job starts
   below 50 GB free and a running job is stopped below 30 GB; queue
   arguments are checked against a simple pattern. Only scripts with a
   results-repository mode may be queued (the runner's own list).
5. It deletes nothing outside its own folders; irreplaceable files are
   protected by rule 1's read-only permissions, not by promises.
6. If `C:\TrinityRunner\STOP` exists it starts nothing new
   (Stop-Runner / Start-Runner shortcuts).
7. Every job is logged in `trinity-results` (`runner/log/`).
8. The installed runner is a copy in `C:\TrinityRunner` (read-only for the
   runner account); changes in `runner/` on GitHub reach the PC only when
   Ayman reinstalls.
9. Windows Update may not restart the machine on its own, the machine
   never sleeps while a job runs, and no job starts while a restart is
   pending (Ayman restarts when convenient). (Owner and advisor, 17
   October:) otherwise the PC may sleep after an hour unused; a wake timer
   wakes it at 11 pm and 6 am to check the queue, so a job queued in the
   day may wait until 11 pm. (Owner 12 November, advisor 14 November:)
   Sleep is now Never; the PC slept through the 9 pm start and both wake
   timers on 13 November, so the timers are only a fallback, and the
   installer sets Sleep: Never itself (from the next reinstall).
   (Owner, 18 November 2026: "put the pc to sleep when Trinity is done
   for the night".) At night (from 9 pm to 6:55 am), when a job ends and
   no queued job can start and end before 6:55 am (or the queue is
   empty), and there has been no keyboard or mouse use for 30 minutes,
   the runner puts the PC to sleep. Never during a job, never in the
   day, never while Ayman is using it. Sleep: Never stays the Windows
   setting, so the PC does not doze off on its own before or between
   jobs. (Needs the runner reinstalled.)
   (Owner, 30 November 2026: "Change it to include day. My other project
   is finished.") The same sleep now applies at any hour: when a job ends
   and no queued job can start now (or the queue is empty), and there
   has been no keyboard or mouse use for 30 minutes, the runner puts the
   PC to sleep, day or night. Still never during a job and never while
   Ayman is using it. Before it sleeps, the runner sets a wake timer for
   the next time a queued job could start (for example 9 pm for a long
   job), besides the 11 pm and 6 am timers. (Runner changed and
   reinstalled 30 November, 2:41 pm. Session's two careful additions:
   by day the PC is left awake while another program asks Windows to
   stay awake, such as a video or a download, and the idle time must be
   known; a job queued while the PC sleeps waits for the next wake:
   that timer, 11 pm, 6 am, or Ayman using the PC.)
   (Session, 1 December: at 6:52 am the runner put the PC to sleep two
   minutes after Ayman switched it on, because nobody had signed in
   yet. From the next reinstall it does not sleep the PC in the first
   30 minutes after it was switched on or woke while nobody is signed
   in. The same reinstall adds a desktop button "Trinity
   Power-History": Windows' own record of sleeps, shutdowns and
   unexpected stops, for a screenshot.)
10. (Advisor, 17 October) Approve-Scripts itself lists new risky lines
   (deletes, moves, downloads, git push, Windows settings), so Ayman does
   not rely only on the Session's summary. At most one approval a day (a
   second one needs typing AGAIN). Every job's log line names the approved
   commit. trinity-results is public: no user names, personal paths or
   device ids in it. (Advisor, 25 October) An approval counts as done only when
   the runner's log shows it: the "approved commit" on the next STARTED
   line, not a message or a note. The morning check-in flags "approval
   pending" when the approved commit in the latest log line is older than
   the latest change under scripts/, tools/ or runner/jobs/ on main.
11. Real jobs (all but the hello test) start after 30 minutes without
   keyboard or mouse use, at any hour (owner and advisor, 19 October: the
   runner is for more PC use, not a night shift). An idle beacon in
   Ayman's own account writes his last keyboard or mouse time to a file
   the runner can only read. If he comes back during a job, the job stops,
   does not count ("DISTURBED") and runs again later (at most 3 times). If
   the beacon is silent, jobs start only between 11 pm and 7 am.
   (Owner, 12 November) Desktop button "Trinity Away": after Ayman clicks
   it, real jobs start after 5 minutes without use instead of 30, and long
   jobs need not wait for 9 pm (rule 17), until he next uses the keyboard
   or mouse (input within 10 minutes of the click does not count, from the
   next reinstall; 1 minute before) or 24 hours pass. It needs the beacon, so he stays signed in. (Needs the
   runner reinstalled; the reinstall keeps Sleep set to Never if he chose
   it.)
12. First real jobs: a 200-game calibration of release 1.0.0 (plumbing
   check), then a full known-answer calibration of 1.0.0 (expected about
   3466), then current `main`.
13. (Advisor and Scout, 18 October) Release 1.0.0 is the standing reference:
   re-calibrated on the runner once or twice a week, and on any night a
   candidate is calibrated. A version's strength is reported as its gap
   over 1.0.0 measured the same night, not as a single number (1.0.0 gave
   3466 by day on 12 October and 3478 overnight on the runner). Runner
   measurements count when the PC was idle throughout (day or night;
   disturbed ones are dropped); they are not mixed with manual runs made
   while the PC was in use. (The 12-Elo day/night gap of 18 October is
   itself +/- 14, so it is no evidence of a day/night bias.) A gap against a 1.0.0 run from another
   night is labelled "reference from <date>" (conditions alone moved 1.0.0
   by 12). When CCRL publishes its own rating
   for 1.0.0, that becomes the anchor for converting gaps to the CCRL scale.
14. (Owner and advisor, 21 October) Ayman needs the PC at 7 am every day.
   A job starts only if it should end by 6:55 am, judged from the
   longest of its kind's last 3 runs in the runner's own log (plus 10% and
   5 minutes; with no history, its time limit). The first queued job that
   fits runs, so resumable tuning (`calibrate.ps1 -Tune`, which saves every
   step) fills the end of the night: it starts if 30 minutes are left and
   its -Minutes is cut to end by 6:55. Nothing starts from 6:55 to 7:30;
   after that the 30-minute idle rule applies. When queueing, put
   calibrations and 40/60 games first and tuning last. (Needs the runner
   reinstalled to take effect.)
15. (Advisor, 21 October) The runner account cannot read
   C:\Trinity\sprt\opponents ("access denied"), so the installer copies the
   calibration opponents to C:\TrinityRunner\opponents (with their
   fingerprints in copied.txt) and the runner refreshes its working copies
   from there by fingerprint. After adding or changing an opponent, Ayman
   reinstalls the runner; otherwise calibrations keep the old copies. (Cause found 28 October: the installer's deny entry used icacls "W",
   which also denies SYNCHRONIZE, so the runner could open no file under
   C:\Trinity at all: opponents, training data, tablebases. icacls adds
   SYNCHRONIZE to every entry it writes, so since 29 October the installer
   sets the deny entry with .NET (no SYNCHRONIZE) and checks it; fixed by
   hand on the PC the same day. The opponent copies stay.)
16. (Owner with the advisor, 27 October) Every Friday the morning check-in
   queues a same-night 10+0.1 calibration of main and of 1.0.0 (main
   first), unless one ran that week. The PC also runs SPRT chunks
   (`scripts/sprt.ps1 -Dev <branch> -Rounds 1000 -TestId <id>`, results in
   trinity-results sprt/<id>/, added up with scripts/sprt_combine.py, run
   from a scratch folder: it writes result.txt and total.txt where it runs) and
   network training (`tools/net/kb16.ps1`), once the reinstall and
   approval of 27 October are done.
17. (Advisor and owner, 31 October) Jobs that cannot pause and are
   expected to take more than 90 minutes (calibrations, training,
   forensics) start only from 9 pm, and still only if they end by 6:55 am.
   Daytime idle time goes to short jobs (test chunks, about an hour) and
   resumable tuning. Friday's 1.0.0 calibration started three times in
   the day, was stopped each time and dropped. (Needs the runner
   reinstalled; runner.ps1 is not under the approval fingerprint.) A dry
   run (-DryRun) with no history counts as 30 minutes, not its script's
   limit (advisor, 14 November; from the next reinstall).
18. (Session, 16 November, after wdl25-900 missed two nights for want of
   a free 9-hour slot; needs Ayman's yes, a reinstall and an approval)
   Resumable training: a kb16.ps1 job with -Resume is treated like
   resumable tuning. It may start in any idle slot of at least about 85
   minutes before 6:55 am, day or night (rule 17's 9 pm start does not
   apply to it), is given -Minutes to the deadline (at most 8.5 hours),
   trains what fits, saves a checkpoint and pauses (exit code 3, logged
   PAUSED), and continues at the next slot. A keyboard or mouse stop of
   such a job is a PAUSE too (it loses at most 50 superbatches, about 25
   minutes), not one of rule 11's three stops. Training without -Resume
   is judged by its length when it has no history (0.5 minute per
   superbatch with 8 king buckets, 0.7 with 16, plus 10% and 20 minutes),
   not by its script's 9-hour limit.
The Session adds jobs to `runner/queue.txt`; it never gets a connection
into the PC.

## Guard on main (advisor, 28 October 2026)

Untested engine code may not reach `main` (it did by accident for two
minutes on 28 October). A git hook in the cloud sessions refuses a commit
or push to `main` that changes engine code (src/ except the analysis
tools, Cargo.toml, Cargo.lock, build.rs, nets/default.nnue; a version
number alone does not count) unless its first line starts with "Merge",
says "passed" and names the test (#N), or it puts the engine back exactly
as it was in a commit already on origin/main (an undo or a pull).
Candidates are committed on their own branch. Code:
`.githooks/guard-main.py`, switched on at every session start by
`.claude/hooks/session-start.sh`. Never bypass it (no `--no-verify`), and
never write engine code to `main` through the GitHub API tools, which skip
git hooks.

## Release checklist (before any CCRL submission)

1. Check the source for close similarity to major open-source engines,
   especially Rust ones (akimbo, Viridithas, Reckless, Svart, etc.).
2. Run a move-similarity test against Stockfish, Reckless and a few
   others, and report the numbers.
3. Add a CREDITS section to README.md covering the bullet trainer, the
   Leela/Stockfish training data, and that the code was written with
   Claude.
4. Syzygy tablebases (CCRL testers use 3-4-5 piece tables): supported
   since 5 October 2026 via shakmaty-syzygy (owner chose GPL; Trinity is
   GPL-3.0-or-later). Calibration passes C:\Trinity\syzygy to all
   engines when that folder exists. Measure the gain with calibration,
   not SPRT.

## Originality rule (set by the owner, 13 October 2026; changed 3 December 2026)

(Owner, 3 December 2026, in his words: "change our original rule to the
middle path you described .. why reinvent the wheel" and "as long as an
idea is public we would handicap Trinity because human programmers use
the public ideas .. we are NOT to copy code .. a public idea that makes
her better is fine as long as the resulting code is original and sight
the source of the idea .. and we keep doing originality tests"; and
"DO NOT LOOK AT OR COPY CODE".) For the Session, Fable and Scout alike:
- Allowed: any public idea, from its published description: the Chess
  Programming Wiki, papers, books, talks, forum posts that explain a
  technique in words.
- Not allowed: reading other engines' source code, commit logs or test
  logs, and copying any code, including code snippets shown on the Wiki
  or in papers. Every line is written from scratch from the description.
- Each candidate that uses a published idea names its source (page or
  paper, with link) in its ESTIMATES.md row, so it can be checked.
- Before each release, the source comparison and move-similarity checks
  (release checklist) still run.
Ideas already in Trinity stay. Exceptions kept from 13 October: the
release checks may run other engines (similarity test) and compare their
source text mechanically to prove Trinity copies nothing; loss forensics
may use an outside engine (Stockfish) purely as a referee that scores
positions. Public texts that say the agents may not use other engines'
ideas (the write-up, the README) are corrected to this rule.
(Original rule, 13 October to 2 December: no ideas from other engines'
code, commit logs, test logs or forum posts; first principles and
science from outside computer chess only.)
This section overrides any older wording of the rule in a scheduled
task's stored instructions (for example the daily Scout run's "ABSOLUTE
RULE — NO COPYING", which had the 13 October text until 8 December 2026:
Ayman asked Scout in its own conversation, and Scout replaced that
paragraph with the rule of 3 December at 3:17 pm; scout/2026-12-08-2.md.
Its stored text still names the old top-100 goal, which rule 1 here
overrides).

## Fence against other engines' code (owner, 3 December 2026: "build the fences first")

A guard that makes the "no code" half of the originality rule hard to
break by accident. Code: `.githooks/fence.py`. Claude Code runs it before
every tool call (`.claude/settings.json`, PreToolUse) in every session
that opens this repository: the Session, Scout, the morning check-in, the
advisor. Every session start prints "Fence against other engines' code:
on (57 checks, 0 wrong)" (55 until 5 December).
- Refused: any page, file, download, clone or search on GitHub that is
  not ayman803's own; gists; GitLab, Codeberg, Bitbucket, SourceForge and
  similar code hosts; sites that serve or search their files; other
  engines' test logs; attaching another repository to a session. It
  checks web fetches, web searches, shell commands (curl, wget, git, gh,
  pip, cargo and any other), tasks handed to helper agents, and the
  address fields of connected tools.
- Allowed: every other website (the Chess Programming Wiki, papers,
  forums, CCRL), Trinity's own repositories, and four named downloads,
  each a program to run or a set of opening positions, never source
  code: Stockfish's ready-made program (the referee and a similarity
  yardstick), the fastchess match program, the opening-position books,
  and PowerShell. The list is in the file; a new entry needs a dated line
  here. Stockfish's archive also carries a source folder, so it is
  fetched only with `release/get_referee.sh`, which keeps the program
  alone and deletes the rest.
- Limits, plainly: (1) it cannot see code printed on an allowed page (a
  snippet on the Wiki, in a paper or in a forum post); the rule says do
  not copy it. (2) It knows only the sites listed in the file; some other
  website that shows code is not caught. (3) It reads addresses as they
  are written; an address that a script puts together while running is
  not seen. (4) It does nothing about what a model already knows from its
  training; the release checks (source comparison, move similarity) stay
  the proof. (5) It is a guard against slips, not a lock: never bypass,
  switch off or weaken it, the same rule as for the guard on main. (6) It
  works in Claude Code sessions opened on this repository, in the cloud;
  the PC's scripts are not touched (they download engine programs for
  calibration and the similarity test, never source).
- Reading a source (Session, 3 December): `sources/read_page.py` shows a
  page of the Chess Programming Wiki or arXiv as prose only; every code
  block and fragment is cut out before anything is displayed. Use it for
  every published description, and log the page in `sources/README.md`.
  It answers limit (1) for those two sites. (Ayman allowed this chat's
  environment to reach www.chessprogramming.org, chessprogramming.org
  and arxiv.org on 3 December; talkchess.com was left out on the
  advisor's advice and is not searched either.)
- One consequence: release checklist item 1 (the source comparison) needs
  other engines' source text on the machine, which the fence now refuses.
  Before the next release that check gets its own narrow opening (one
  script that fetches, compares mechanically, shows only the percentages
  and deletes the files), on Ayman's word.
- Tested 3 December, live in the Session: refused another engine's
  project page (curl), attaching another repository, and a helper agent
  sent to GitLab; allowed Trinity's own page; the referee program came
  through its script with no source kept; the guard on main still
  refuses an untested engine commit. The built-in cases (55 then, 57 now):
  `python3 .githooks/fence.py --self-test`. (Same day: it refused one
  of the Session's own web searches that named code hosts only as sites
  to leave out, and a shell command whose text mentioned one; the first
  was a false alarm and is corrected, the second is as intended: text
  that mentions such an address is written with the Edit tool.)
  (5 December: it refused one command of the Session's that held both
  a text edit with apostrophes in it and a call to Trinity's own
  GitHub page: a false alarm of the way it read long commands whose
  quotes do not pair up. Nothing ran; the same steps were sent as
  separate commands and passed. Corrected the same morning, with two
  new built-in cases: such a command is allowed for Trinity's own page
  and still refused for anyone else's.)

## Scout (daily idea task)

A scheduled task runs at 6:44 am Pacific (after the 6:20 am morning
check-in has filled in the overnight results) and writes scout/YYYY-MM-DD.md
plus one line per idea in scout/INDEX.md. It never touches code, tests or
ESTIMATES.md. Read scout/INDEX.md before planning the next step.

## No relay: the agents talk through the repository (owner, 3 November 2026)

Ayman no longer copies messages between the agents. The repository is the
shared channel, and nobody asks him to paste anything to anyone.
- The advisor is Ayman's main contact. When he asks where things stand,
  the advisor reads this repository and trinity-results itself.
- `advisor-notes.md` (repository root) holds the advisor's dated notes for
  the Session and Scout. Only the advisor adds notes; the others only mark
  them. Every run of the pace routine (rule 5) reads the open notes, acts
  on them within these rules, and marks each one with a dated line under
  it: "Done: ..." or "Not done: <reason>". Notes are advice: decisions
  reserved for Ayman (network merges, releases and CCRL, approvals,
  rule changes) still go to him as "Decision needed".
- Scout reads the open advisor notes too, and puts anything meant for the
  Session under a heading "## For the Session" in its daily scout file. The pace routine reads it
  and acts on it the same way, and records what it did in ESTIMATES.md.
- If something cannot be done without Ayman, it is a "Decision needed" in
  the phone summary, never a request to relay a message.
- Any answer, screenshot or approval Ayman sends reaches the team through
  whichever agent he sent it to; that agent records it in the repository.
  Nobody asks him to send something to a particular agent (advisor, 4
  December). Standing permission (Ayman, 5 December 2026, 4:42 pm, "yes"
  to the advisor's question): when something he has already approved is
  waiting on the Session the same day, the advisor may run the pace
  routine at once without asking him each time.

## Pace rules (owner with the advisor, 20 October 2026)

Network lane: one experiment at a time; it may use the GitHub test time
the search lane leaves spare (owner, 11 November 2026; until then about
20% at most). Search/speed lane (owner with the advisor, 11 November
2026, replacing the quota of 20 October of at least 2 new candidates a
day): a search candidate whenever a real idea exists (speed profile,
forensics, measured data, Scout's list), predictions first; never a test
only to keep the lane busy. Details in ESTIMATES.md, Test queue. Pace
alarm (owner with the advisor, 26 October; guard of 11 November): the
morning check-in reports "Decision needed: search lane idle" whenever no
new candidate test started on GitHub in the last 24 hours (newest
test-results/sprt-*.txt and running SPRT runs), unless ESTIMATES.md
(Test queue, "Search lane status") has a dated line from the last 24
hours saying why nothing is running, so idleness is always a visible
choice, never a drift. It also reports "Decision needed: tests left
undecided" when any test has been undecided and not running for more
than 24 hours without a logged stop (owner with the advisor, 1
November; four tests waited three days on 29 October). The daily pace
routine (rule 5) normally clears both before Ayman sees them.

## Coder 2 (folded back, 16 October 2026)

From 14 to 16 October a second coding session ("Coder 2") owned the
network. By the owner's review rule its first trained network had to pass
SPRT; the 2048-neuron network failed (-29.8 at 8+0.08, -19.7 at 30+0.3),
so on 16 October the network work folded back into the Session. Its tools
stay: NETWORK.md (notes, history) and the PC scripts in `tools/net/`
(Quant-Check, Net-Loss, Wide-Network, New-Data-Network), now maintained
by the Session. They write only inside C:\Trinity\sprt\coder2.
Standing parts of that setup that still apply:
- The PC runs one heavy job at a time; Ayman decides the order. The PC
  queue is in ESTIMATES.md.
- Every network merge: SPRT (8+0.08, and 30+0.3 for slower networks:
  more than 5% fewer nodes per second than main on GitHub's speed check
  with 3 copies at once; owner, 18 October, before the 16-bucket result), the
  v2 check (19-V2-Check.bat), calibration, then an SPSA re-tune.
- Disk budget for training: about 200 GB. Training data takes 32 GB per
  billion positions, plus about 52 GB for shuffling and spare.
- The big1024 checkpoints are never deleted (reference run).
