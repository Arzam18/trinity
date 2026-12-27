# Trinity 2.0: the full run on AWS, click by click

For Ayman. **Do not start this before the Session says "start the full
run".** Four things have to be in first: Amazon's yes to 96 cores (in, 26
December), the Credits page, the wide network's last pair (tonight), and
the Session's word.

**What it does (third start, 27 December, afternoon):** AWS rents one big
machine (96 cores) for about 31 hours. Trinity plays herself, the positions
are shuffled and saved in a private storage box of yours, and the machine
deletes itself. AWS may charge at most $2.00 an hour, and a timer deletes the
machine after 31.2 hours, so **never above $63**, from the credit. (The first
start was refused: the price was $1.81 and our ceiling $1.70. The second
stopped itself after 40 million positions, being too slow for its time;
those are kept, in the storage box of `trinity-full-2`, as
`turn0-big-1.data`.)

It is the same as the trial, with another file and another name.

## Part 1: start it (5 minutes)

1. Open this page:
   https://github.com/ayman803/trinity/blob/main/cloud/turn-zero-full.yaml
   At the top right of the grey bar above the text, click the button with
   an arrow pointing down (its hint says **Download raw file**). The file
   `turn-zero-full.yaml` lands in your **Downloads** folder.
2. Open this page and sign in to AWS if it asks:
   https://us-east-2.console.aws.amazon.com/cloudformation/home?region=us-east-2#/stacks/create
   At the top right it should say **Ohio** (or us-east-2).
3. Leave **Choose an existing template** as it is. Under **Specify
   template** click **Upload a template file**, then **Choose file**, pick
   `turn-zero-full.yaml` from Downloads, and click the orange **Next**.
4. In the box **Stack name** type `trinity-full-3`. Change nothing else.
   Click **Next**.
5. Change nothing on the next page. If at its bottom there is a box
   beginning **I acknowledge that AWS CloudFormation might create IAM
   resources**, tick it. Click **Next**.
6. On the last page scroll to the bottom (tick that box if it is here
   instead) and click the orange **Submit**.

**It worked** when, after about 3 minutes, the status under `trinity-full-3`
turns green and says **CREATE_COMPLETE**. Send "it is running" and the
time. Nothing depends on your computer after that.
**It did not work** if it turns red or says ROLLBACK: send a screenshot of
the **Events** tab. Nothing is running then, and nothing costs money. (The
most likely reason is that no big machine is free at our price just now;
then we try again a few hours later.)

## Part 2: two hours later (1 minute)

1. Open https://us-east-2.console.aws.amazon.com/cloudformation/home?region=us-east-2#/stacks
   and click `trinity-full-3`, then the tab **Outputs**, then the link in
   the column **Value**.
2. Click the folder **turn0/**, then the file name **report.txt**, then
   the button **Open** (top right). Send a screenshot of that text: it
   shows how fast she is and whether the run goes on.

## Part 3: the day after (about 28 GB to download)

1. Go to the folder **turn0/** as in Part 2, open **report.txt** again and
   send a screenshot. Its last line should say **END: DONE**.
2. **See that the machine is gone.** Open
   https://us-east-2.console.aws.amazon.com/ec2/home?region=us-east-2#Instances:
   The line `trinity-turn-zero-full` must say **Terminated**, or be gone
   from the list. If it says **Running** more than 32 hours after the
   start: tick it, click **Instance state** at the top right, then
   **Terminate (delete) instance**, and tell me.
3. On the PC, in the folder **turn0/**, look for the files with **big** in
   their name: `turn0-big-2.data`, `turn0-big-3.data` and `turn0-big-4.data` here, and
   `turn0-big-1.data` in the storage box of `trinity-full-2`. For each one: tick the box left of it and click
   **Download** above the list. They are up to 10 GB each. Leave the other
   files alone; they are safety copies.
4. When all of them have finished (no file in Downloads ends in
   `.crdownload` or `.part`), open **Downloads** in File Explorer, select
   the big files, press **Ctrl+X**, go to the folder
   `C:\Trinity\sprt\coder2\data` and press **Ctrl+V**.
   There you will see them next to `big-1.data` to `big-4.data`.
5. Send a screenshot of that folder. The Session then asks for one click
   on **Trinity Approve-Scripts** and trains the network.

If any page looks different from this, stop there and send a screenshot.
