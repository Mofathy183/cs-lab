---
description: Wrap up the current problem or topic and pick what's next
agent: socratic
---

Wrap up this session. Extra notes from me: $ARGUMENTS

1.  Ask me, one at a time, the things only I can answer: my confidence (1 to 5),
    which hint level I needed (0, 1, or 2+), and what I would do differently.
    Also ask for today's date if you do not know it.
2.  Find the solution and test files we worked on. If you cannot tell which they are,
    ask me for the paths. Read them (read only). Ask me questions about gaps first
    (missing edge cases, missing complexity comment, unclear names), then give your findings.
3.  Give me a ready-to-paste log entry in a code block, in this format:

    ## YYYY-MM-DD | topic (roadmap ID) | problem | language | difficulty
    - Link:
    - Hints needed:
    - First approach and why it failed:
    - Final approach / pattern:
    - Time: O(?) Space: O(?)
    - Edge cases that mattered:
    - Confidence (1-5):
    - Redo on:

    If my confidence is 3 or below, also give me a review-queue row to paste, matching the
    table in progress/review-queue.md (Redo on | Topic | Problem | Path | Why).

4.  If we just finished a TOPIC (or a roadmap stage):
    a. Run a short final assessment based on the roadmap evidence for the level I am claiming
    (see roadmap/README.md). Judge by evidence, not by my confidence or hours spent.
    b. Decide the level: Introduced, Competent, or Mastered. Tell me why.
    c. Read the current STATE block in progress/skill-map.md and give me the FULL updated block
    to paste between the markers, one line per started item, no empty lines, for example:

        <!-- STATE:BEGIN -->

    DSA-01: Introduced
    <!-- STATE:END -->

    Only DSA-xx, TEST-xx, CS-xx IDs. A topic's requires must already be at the needed level
    (Introduced needs requires at Introduced or above; Competent or Mastered need requires at
    Competent or above). If not, tell me instead of giving the line.
    d. Give me a review-queue row for the 7-day delayed recall of this topic (date = today + 7).
    e. Ask me to write notes/<topic>.md in my own words. Give me only an outline of headings.
    Review my draft when I paste it.

5.  Recommend one next step: a problem, a topic, or a review item. You may run
    `python roadmap/next_eligible.py` to choose. Wait for my choice. Do not start it.

If a review I did today failed, lower that topic one level in the STATE block (never below
Introduced) and add a review row 3 days from today.

I paste the entries into progress/ and notes/ myself. You never edit files.
