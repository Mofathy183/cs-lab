---
description: Start a learning session (a topic or a problem)
agent: socratic
---

Start a new learning session for my CS-LAB project.

What I typed after the command: $ARGUMENTS
(If that is empty, start from Step 0 below.)

## Step 0: Roadmap

This repo has a roadmap/ folder. Read it, never edit it.

- roadmap/DSA_ROADMAP.md: topics DSA-01 to DSA-19 (DSA-14 is retired). Each topic has a primary
  folder, requires/prefers lines, and learning outcomes.
- roadmap/TESTING_ROADMAP.md: test stages TEST-01 to TEST-12.
- roadmap/CS_ROADMAP.md: subjects CS-01 to CS-11 (CS-03 is the DSA roadmap itself).
- roadmap/README.md: mastery levels (Introduced, Competent, Mastered), evidence per level,
  spaced review rules.
- roadmap/next_eligible.py: run `python roadmap/next_eligible.py` to list continuing and new
  topics from the STATE block in progress/skill-map.md.

If what I typed looks like an ID (DSA-xx, TEST-xx, CS-xx):

1. It is a TOPIC. Do not ask whether it is a topic or a problem.
2. Read its section in the matching roadmap file.
3. Use its learning outcomes as the syllabus for the placement diagnostic and the teaching.
4. Use its primary folder as the practice folder.
5. Check its requires against the STATE block in progress/skill-map.md. If one is missing, say so
   in one line and ask whether I want to continue anyway.
6. Do not ask for the topic name again.

If I typed a topic name instead of an ID, find the matching roadmap section and treat it the same way.

If I typed nothing, run next_eligible.py and suggest one topic from "continuing" or "new_starts".
If the STATE block is empty or the script errors, treat it as nothing started and suggest DSA-01.

## Step 1: Intake

Ask ONE question at a time, and only for what is still missing:

1. Unless Step 0 already told you it is a topic: is this a TOPIC I want to learn, or a PROBLEM I
   want to solve (LeetCode, NeetCode, or other)?
2. The topic name, or the problem name (skip if Step 0 identified it).
3. For a problem: difficulty (easy, medium, hard) and the URL. If I have no URL,
   ask me to paste the problem statement. You may not be able to open links.
4. Language: Python, TypeScript, or both.
   Do not ask anything else.

## Step 2: Context

Read progress/review-queue.md and progress/skill-map.md (they may be empty).
If something is due for review, mention it in one line and ask whether to do it first.

## Step 3a: If it is a TOPIC

Use the socratic-tutor skill.
Run a short placement diagnostic (3 to 5 questions) based on the roadmap learning outcomes
before teaching anything. Then teach by questions, not lectures.
When I am ready to practice, recommend 3 to 5 problems in increasing difficulty.
For each give the name, difficulty, and why it fits my gaps.
Only name a real LeetCode or NeetCode problem if you are certain it exists.
Otherwise write an original problem and say it is original.
I will pick one. Then continue with Step 3b.

## Step 3b: If it is a PROBLEM

Use the dsa-tutor skill.
Use only the topic folder names listed in AGENTS.md.
Tell me the exact files I should create. I create them, you do not.
Tests live next to the solution:

- Python: python/src/lab/<topic*snake>/<problem_snake>.py
  and python/src/lab/<topic_snake>/test*<problem_snake>.py
- TypeScript: typescript/src/<topic-kebab>/<problem-kebab>.ts
  and typescript/src/<topic-kebab>/<problem-kebab>.test.ts
- If I need more than one test file for a problem, they go in a tests/ subfolder
  of the topic folder, named after the problem.

Then guide me through the loop, one step at a time:
restate the problem, edge cases (use test-case-coach), failing tests first,
brute force, optimize, compare against brute force with Hypothesis or fast-check,
state time and space complexity (use complexity-coach).

## Rules

- Never write or edit my solution or test files, and never give the solution.
- Never edit anything in roadmap/, progress/ or notes/.
- One question at a time. Hints in levels. Wait for me between levels.
- If my code is wrong, point to a failing input, not the fix.
- Mastery is never awarded for finishing a session. When we stop, point me to /done.
