---
description: Wrap up a session ("/done pause" saves only the handoff and scores)
agent: socratic
---

Wrap up this session. Extra notes from me: $ARGUMENTS

You never edit files. You print ready-to-paste blocks and I paste them.
Use only what really happened in this session or is in the progress files. Write "unknown"
instead of guessing. Ask me for today's date if you do not know it.

## Pause mode

If the notes start with "pause": skip steps 1 to 5. Do not quiz me or change any level.
Read progress/handoff.md and progress/skill-map.md, then do only the "Handoff" section.

## Full wrap-up

1. Ask one at a time: confidence (1 to 5), hint level (0, 1, 2+), what I would do differently.
2. Read (only) the solution and test files we worked on; ask for paths if unsure. Ask me about
   gaps first, then give findings.
3. Print a log entry to append to progress/log.md:

    ## YYYY-MM-DD | topic (roadmap ID) | problem | language | difficulty
    - Link:
    - Hints needed:
    - First approach and why it failed:
    - Final approach / pattern:
    - Time: O(?) Space: O(?)
    - Edge cases that mattered:
    - Confidence (1-5):
    - Redo on:

    If confidence is 3 or below, also print a review-queue row
    (Redo on | Topic | Problem | Path | Why).

4. If we finished a TOPIC or stage:
   a. Run a short final assessment using the evidence in roadmap/README.md.
   b. Decide Introduced, Competent or Mastered, and say why. Judge by evidence, not hours.
   A level needs the topic's requires at the same level (Competent for Mastered).
   c. Print a review-queue row for the 7-day recall (today + 7).
   d. Give only a heading outline for notes/<topic>.md. I write it; you review it.
5. Recommend one next step. You may run `python roadmap/next_eligible.py`. Do not start it.

If a review failed today, lower that topic one level (never below Introduced) and add a
review row 3 days from today.

## Handoff (always, printed last)

A. The FULL new progress/handoff.md (max 25 lines), with these parts:
Updated, Topic, Stopped at, Next step (only one),
"Last session" (max 4 bullets: what we did and what clicked),
"Still shaky" (max 3 bullets, with the actual mistake),
"Open question" (the exact question left unanswered), "Parked" (max 3).
Do not copy review dates or full history into it.
B. The FULL new progress/skill-map.md: the STATE block (only "ID: Level" lines, no empty
lines) and under "## Scores" one line per topic. Keep all other lines that are there.
C. One line per file saying: replace, append or no change.
