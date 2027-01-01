# What Ayman decided, and why

Kept by the advisor from 27 December 2026, at Ayman's request ("git .. you
need to include more details like this"). One entry for each decision: his
words, what he was asked, why, what it costs, and how any fact in it is known.
Newest day first. Times are US Pacific. Earlier decisions are in CLAUDE.md
and ESTIMATES.md.

## 28 December 2026

- **6:18 pm, the PC rests between jobs.** "I want pc to sleep between
  tasks...pc is a machine that overworked breaks down". It is his machine and
  his call. The rule: 30 minutes asleep after every job of more than 90
  minutes (the advisor's figure), and no job queued only to fill time. Cost:
  about half an hour a pair; if the wake alarm ever fails, the 11 pm and 6 am
  alarms are left. Known from the log: from 10:15 am on 28 December the PC
  was to work without a break until the next morning.
- **10:07 am, long jobs start from 7 pm in place of 9 pm.** "i always T A
  before dinner not later than 6:30pm .. change 9pm to 7pm". Why it helps:
  a pair takes about 9 hours, so from 9 pm it ends at about 6 am with little
  to spare; from 7 pm about two more hours are left for training. Cost: none;
  one reinstall. Known from the runner's log: the pair of 27 December took
  256 + 276 minutes.
- **10:01 am, his habit.** "i NEVER shut down .. when i step away hit Sleep".
  He now uses Trinity Away in its place. The runner is to set its alarm early,
  so that his own Sleep no longer loses it (runner.ps1, `Invoke-Sleep`, sets
  it only on its own way to sleep). Same reinstall.

## 27 December 2026

- **9:50 am, approval at the PC** (0040decd01, two scripts, one delete line).
  It covers the clean-up of about 110 GB of old re-scored positions; the
  Session reads the PC's list before anything is deleted.
- **9:52 am, tonight's test without the wide network.** "Yes, test Trinity
  without the wide network". Why: the wide network missed its line (+10.9 +/-
  11.7 over ten pairs; +10 with the margin clear of zero was needed), so a
  build holding it could not be released. Chance of passing about 4 in 10,
  against 7 in 10 with it.
- **9:53 am, the AWS run may start,** with no training on its positions until
  the referee's last check on the scores is in. "yes".
- **Morning, in the referee's chat, one second try for turn zero** if the
  first reading is below zero; its change is written down before that reading.
- **10:46 am, look at how we measure.** "this is an internal bug not
  Trinity". Why: our PC gives 1.2.0 about +54 +/- 16 over 1.0.0, CCRL about
  -5 +/- 33. The referee wrote the plan, Scout carries it out. No version is
  offered to CCRL on our PC's number alone while it is open.
- **10:51 am, eight other engines' programs** for that study: "yes". He
  downloaded them himself; Scout stored them in his private repository at
  11:19 am.
- **11:32 am, three extra Scout runs a day** (12:44, 5:44 and 10:44 pm), "yes
  but only for this new measurement idea". The advisor turns them off when
  the study is finished.
- **12:34 pm, the longer AWS run,** 31 hours, at most $63 from the credit:
  "yes". Details: docs/trinity-2-aws-log.md.
- **3:14 pm, the lower minimum of the AWS run** (650 million in place of 700
  for this run alone, set by the advisor without asking): "its ok i see those
  as estimates only and recalled the 800". Closed. Forecast in all: about 780
  million.
- **2:54 pm, the rule on AWS money.** "credits are free money not out my
  pocket". The credit may be used; a charge to his card needs his OK first.

## 30 December 2026

- **6:59 am, contempt's ten nights on the PC.** Asked: "May we drop
  contempt's ten nights on the PC?" Ayman: **"Set it aside for later"**.
  So they are neither played now nor cancelled. Why it was asked: the
  first look (pool #26, 10+0.1, 13,500 games a build) read +0.9 +/- 4.3;
  the written line (0 or above) said go ahead, but Scout puts the chance
  of meeting the +10 line and its confirming pairs at about 2 in 100 if
  the true value is +1. What it saves: ten PC nights, for main alone, the
  training, the faster wide network, or rest. The advisor reads it so
  that the review does not wait for contempt.
- **The hourly runs, one week on** (promised on 23 December for today;
  counted by the advisor from the commit times, 23 December 2 pm to 30
  December 7 am). The Session's hourly slots with at least one commit: 85
  of 105 (by day, 23 to 29 December: 9 of 9, 14, 11, 15, 15, 11 and 10 of
  16). The referee's: 58 of 99. Six engine
  changes merged, three of them outside the 7:11 am run (lto,
  attack-history, after-look). Limits: a commit is only a sign that a run
  found something, and some came from Ayman talking to the Session.
  Advice: keep them until the review on 16 January, then look again.
- **7:34 am, one last test of contempt, at 30 instead of 8, on GitHub:**
  "yes", with the referee's change (verdict
  2026-12-30-referee-note-contempt-30.md). Why 30: at 8 it changed almost
  nothing (62.1% drawn against 62.4%). Why the early-draw rule goes off for
  both builds: the match program stops a game as drawn when both sides
  show nearly level scores, and contempt changes the scores she shows; so
  two things would change at once. One try only; the score decides, not the
  draws. Cost: no PC time, no money, several hours of GitHub's machines,
  behind the wide network and the fourth shelf. The advisor's odds that it
  makes her stronger: about 1 in 10.
- **8:07 am, the PC by day.** "Let pc work 24 hrs and sleep between
  things". So planned work may follow on by day and night while he is
  away, with the 30-minute sleep after every long job. It replaces the
  pause by day of 28 December ("Pc needs a break").
- **The hourly runs, the second half of the count** (4 pm): the wait from a
  GitHub result (tests and pool runs, 7 am to 10 pm) to the Session's next
  commit: median 19 minutes, longest 87, over 46 results; the week before:
  median 103 minutes, longest 1,351 (22.5 hours), over 21. No result
  that came in by day waited over 3 hours (9 did the week before). No
  double starts or repeated lines found in the commits. Active hours: 91 of
  113. Limit: the next commit need not be about that result. Advice
  unchanged: hourly until 16 January.
- **4:07 pm, slow games count.** "Fast games are only for sorting ideas. A
  gain counts only when slow games show it, and we stop adding up fast
  gains. -- yes". Now a standing rule (CLAUDE.md, rule 4), with the
  referee's two clauses. Why: the study found that 1.2.0's lead over 1.0.0
  halves from fast to slow games (+107 to +50). It changes what is
  reported, not which tests a change must pass before a merge.

## 31 December 2026

- **The lab: what do the engines ranked 26 to 50 do better?** Ayman's
  question, to the referee, about 3:45 pm: "the engines ranked between 26th
  to 50th have something T doesn't .. how do we learn what they are doing
  better without cheating". Answer: test them from the outside, one skill
  at a time (judgement, thinking, phase of the game), against three of them
  and one engine near her own level. Their programs are run, their code is
  never read. The advisor says yes; Scout writes the plan; it waits behind
  the tests already in line.
- **5:06 pm, pace.** "dont rush anything .. let it play out naturally". The
  tests and the lab keep their order; nothing is hurried for a date.
- **5:07 pm, no review date.** "what date?  eliminate jan 16 date .. no date
  .. we are open forever because we review this project every freakin day".
  The review of 16 January is removed, with nothing in its place. The
  advisor reads it so: nothing parks Trinity by itself any more; the +10
  line stays as the measure of a real gain. The hourly runs, until now advised "until 16 January", go on
  until he says otherwise.
- **5:09 pm, the goal has no date either.** Told that the date of the top-50
  goal (October 2027) was kept and could go too: "yes .. if we hit a brick
  wall and no progress looks likely it will be obvious". The goal is now
  CCRL 40/15 top 50, with no date.
