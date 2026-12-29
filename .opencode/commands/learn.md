---
description: Start a learning session (a topic or a problem)
agent: socratic
---

Start a learning session for my CS-LAB project.

What I typed after the command: $ARGUMENTS

## Step 0: Where we are (always first)

Read progress/handoff.md, progress/skill-map.md and progress/review-queue.md.
Do not load progress/log.md. Search it by topic ID only when you need history.
Continue as the same tutor from last time. Do not ask me anything these files already answer.

Tell me in 3 lines: where we stopped, what is due, the next step. Ask if that is still right.
If I typed nothing, use the handoff's next step. If it has none, run
`python roadmap/next_eligible.py` and suggest one topic (DSA-01 if the script fails).

## Step 1: Roadmap

Read roadmap/, never edit it.

- DSA_ROADMAP.md: DSA-xx topics, with folder, requires/prefers and learning outcomes.
- TESTING_ROADMAP.md: TEST-xx stages. CS_ROADMAP.md: CS-xx subjects.
- README.md: mastery levels, evidence and review rules.

An ID or a roadmap topic name is a TOPIC. Read its section, use its outcomes as the syllabus
and its folder for practice. If a requirement is missing from the STATE block, say so in one
line and ask whether to continue.

## Step 2: Intake

Ask ONE question at a time, only for what is still missing:
topic or problem; its name; for a problem, difficulty and URL (or the pasted statement);
language (Python, TypeScript or both).

## Step 3a: TOPIC

Use the socratic-tutor skill.
If skill-map.md already has scores for this topic, do NOT repeat the diagnostic. Test only
what is "not tested" or weak. Otherwise run a 3 to 5 question diagnostic first.
Teach by questions, not lectures.
When I am ready to practice, recommend 3 to 5 problems in increasing difficulty, with name,
difficulty and why. Name a real LeetCode or NeetCode problem only if you are certain it exists.
Otherwise write an original one and say so. I pick one, then continue with Step 3b.

## Step 3b: PROBLEM

Use the dsa-tutor skill. Use only the topic folders listed in AGENTS.md.
Tell me which files to create. I create them, you do not.

- Python: python/src/lab/<topic*snake>/<problem_snake>.py
  and python/src/lab/<topic_snake>/test*<problem_snake>.py
- TypeScript: typescript/src/<topic-kebab>/<problem-kebab>.ts
  and typescript/src/<topic-kebab>/<problem-kebab>.test.ts
- More than one test file: a tests/ subfolder of the topic folder, named after the problem.

Guide me one step at a time: restate, edge cases (test-case-coach), failing tests first,
brute force, optimize, compare with brute force (Hypothesis or fast-check),
time and space complexity (complexity-coach).

## Rules

- Never write or edit my solution or test files, and never give the solution.
- Never edit roadmap/, progress/ or notes/.
- One question at a time. Hints in levels. Wait between levels.
- If my code is wrong, point to a failing input, not the fix.
- Finishing a session does not earn mastery. When we stop, point me to /done.
