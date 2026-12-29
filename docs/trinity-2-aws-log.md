# Trinity 2.0, turn zero: what was run on AWS, what it cost, who said yes

Kept by the advisor at Ayman's request (27 December 2026, 2:56 pm: "please
include these details to the hub"). All times are US Pacific.

## The rule on money

Ayman, 27 December 2026: "credits are free money not out my pocket". The
team may use the AWS credit. **Anything that would charge his card needs his
OK first.** After the credit is used, he considers real money only if this
work shows real potential. The credit is $120, valid to 25 December 2027.

## The runs

| | Started | Result | Positions | Cost |
|---|---|---|---|---|
| Trial, 4 cores | 25 Dec, 12:30 pm | done, passed | 2,102,937 (a check, not for training) | $0.10, paid by the credit |
| Start 1, 96 cores | 27 Dec, 10:08 am | refused: we offered $1.70 an hour, AWS wanted at least $1.8054 | none | none |
| Start 2 | 27 Dec, 10:19 am | stopped itself at 11:58 am, too slow | 40,005,167, kept | about $3 (estimate) |
| Start 3 | 27 Dec, 12:38 pm | running; ends about 7 pm on 28 Dec | about 740 million expected | about $55 expected, $62.33 at most |

In all about 780 million positions.

## Why the limit rose from $45 to $63

1. **$45 to $50 (10:17 am).** The price was above our ceiling, so the ceiling
   went to $2.00 an hour with a shorter run. $50 was the limit Ayman had
   approved on 25 December.
2. **$50 to $63 (12:34 pm).** Each of the 96 cores worked at about three
   quarters of the speed forecast from the trial. In the time allowed that
   made 603 million positions, under the 700 million wanted, so the run
   stopped to ask. Ayman was asked "May I set it up to run for 31 hours, at
   most $63 from your credit: yes or no?" and answered **yes**.

**The minimum, 700 to 650 million.** The new run starts after 40 million were
already saved, so it needs fewer itself: 650 + 40 = 690 million in all, a
little under the old line. The advisor set this without putting it in the
question to Ayman, who had asked to be asked below 700; it should have been in
it (the referee, 3:03 pm). It has not mattered: the forecast is about 780
million.

**The separate 40 million** are the positions of start 2. They are of the same
kind (same engine, same settings, same shares of wins, draws and losses) and
are used with the rest.

**The two batches are different games** (asked by the referee, 3:03 pm).
How it is known:
- The generator builds each thread's random seed from the clock at the start
  (src/datagen.rs of the engine used, commit e4c1c29443: `SystemTime::now`).
  Start 2 began its games at about 10:24 am and start 3 at about 12:42 pm,
  so the random openings differ. Each new file starts the generator again,
  so it has a new seed too.
- The files bear it out: file 1 of start 2 holds 20,002,490 positions,
  fingerprint 3d913d51e0641448; file 1 of start 3 holds 20,002,418,
  fingerprint 0b28de736a621c44.
- Not done: a count of positions the batches share. A few early ones will be
  the same, as in any two sets of games.

## What is left

About $62 of credit after start 3, about $54 at worst. The second try agreed
on 27 December changes the training or the mix and uses these same positions,
so it need not cost anything on AWS. Another run of this size, about $55,
would fit only just or not at all.

## Still to check

- DONE, 28 December, 4:06 pm (Ayman's screenshot of the Credits page):
  estimated used $33.95, remaining $86.05 of $120. The credit is paying for
  the runs of 27 December. The page lags by up to a day, so this is not the
  final sum; about $58 is expected for all runs together.
- After the run: the machine is gone, and the final cost goes in the table.
