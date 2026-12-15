# CS-LAB: Project Context and Handoff

Last updated: 2026-12-14
Purpose: let a new session resume exactly where the previous work stopped, without re-deriving
decisions. Read it fully before acting. Treat everything marked UNVERIFIED as a claim to check,
not a fact.

## 0. Instructions for the AI reading this file

- This file is context, not a task. Ask the owner what to continue before doing anything.
- Do NOT start Stage B of the roadmap project (section 9). It needs the exact phrase
  `APPROVE STAGE B` from the owner.
- Do NOT create or edit files in `python/src`, `typescript/src`, `progress/`, `notes/`.
  Show text and let the owner paste it.
- Do not repeat research already listed here. Re-verify only what is marked UNVERIFIED.
- For non-tutoring (engineering) tasks, the tutoring rules about hints do not apply to how you
  write documents. The file-protection rules always apply.

## 1. Owner profile and goals

- Backend engineer revisiting computer science fundamentals.
- Goal: stronger DSA, problem-solving, complexity analysis, testing, and production-quality
  code, then OS, architecture, networking, databases, concurrency, distributed systems,
  system design.
- Wants AI as a learning partner (tutor, coach, reviewer), never as a solver.
- Studies about 8 hours per week over 5 days. Pace is flexible. Estimates are never deadlines.
- Python is the primary language. TypeScript is secondary, used selectively for transfer
  practice. Not everything is implemented twice.
- Platform: Windows, PowerShell. Prefers project-local installs.
- Practices on LeetCode and NeetCode problems and on topics.

## 2. Environment

- Editor/agent: OpenCode v2 (agent reported v2.4.6, UNVERIFIED). Commands run in the current
  session. Skills are discovered from `.agents/skills`, `.opencode/skills` and `.claude/skills`.
- Model: Nemotron 3 Ultra 550B through a local FreeLLMAPI router
  (`http://127.0.0.1:31415/v1`, key from env var `FREELLMAPI_API_KEY`). Output limit is 8192
  tokens per reply, so long deliverables must be split into parts. Avoid the `auto`, `fusion`
  and `claude-*` slots for tutoring, because they route to different models per turn.
- `opencode.json` (appears to be global, no project-level one exists): disables the built-in
  `explore` and `general` agents. It also has an `instructions` line pointing to a rules file of
  a different project (Trutina). That line should be moved out of the global config so it does
  not load into CS-LAB sessions. Whether the owner already did this is UNKNOWN.
- Web tools: OpenCode's websearch needs `OPENCODE_ENABLE_EXA=1`. Webfetch availability reported
  by the agent, UNVERIFIED.
- Python project (`python/`, uv): Python 3.14.x, pytest 9.2, hypothesis 6.173, ruff 0.17.x,
  ty 1.4 (ty replaced mypy; no ty config needed because `src` has no `__init__.py`).
- TypeScript project (`typescript/`, bun): typescript, @types/bun, fast-check, biome.
  Versions reported by the agent, UNVERIFIED. `bun test` is the runner.

## 3. Repository layout

Root `G:\CS-LAB`:

- `AGENTS.md` (rules for all agents)
- `.opencode/commands/learn.md`, `done.md` (see section 6). Their existence was reported
  MISSING by the roadmap agent. The owner must confirm with
  `Get-ChildItem .opencode\commands`.
- `.agents/skills/` (11 installed skills, section 4)
- `progress/` : `log.md`, `review-queue.md`, `skill-map.md`
- `notes/` : `README.md`, one file per topic written by the owner
- `python/` : `pyproject.toml`, `src/lab/<topic>/` with `__init__.py`
- `typescript/` : `package.json`, `tsconfig.json`, `src/`
- `roadmap/` : does not exist yet (Stage B will create it)

Fixed DSA topic folders (do not rename, do not add without asking):
`big_o, arrays_strings, hash_maps, linked_lists, stacks_queues, sorting_searching,
recursion_backtracking, trees, heaps, graphs, tries, dynamic_programming`.
Python uses snake_case. TypeScript uses kebab-case (`hash-maps`).

### Decided folder change (colocated tests)

The owner decided to keep tests next to solutions instead of in separate `tests` trees.

- Python: `python/src/lab/<topic>/<problem>.py` with `test_<problem>.py` in the same folder.
- TypeScript: `typescript/src/<topic>/<problem>.ts` with `<problem>.test.ts` in the same folder.
- If a problem needs several test files, they go in a `tests/` subfolder of the topic folder,
  named after the problem. No top-level `python/tests` or `typescript/tests`.
- Required follow-up edits, STATUS UNKNOWN (verify each):
    1. `pyproject.toml`: `testpaths = ["src"]`; ruff per-file ignores for `**/test_*.py` and
       `**/tests/**`.
    2. `AGENTS.md` Layout section and Hard rules updated (protected folders are now
       `python/src`, `typescript/src`, `progress/`, `notes/`).
    3. `learn.md` Step 3b paths updated.
    4. Empty `python/tests` and `typescript/tests` removed.
    5. Use absolute imports in tests, for example `from lab.arrays_strings.two_sum import two_sum`.
    6. `bun test` auto-discovers `*.test.ts` (believed correct, confirm on first test).

## 4. Installed resources

Skills, project-local in `.agents/skills`, installed with the `skills` CLI (`npx skills add ...`).
All 11 were confirmed by `npx skills list`.

| Skill                     | Source                    | Role                                                                          |
| ------------------------- | ------------------------- | ----------------------------------------------------------------------------- |
| socratic-tutor            | janestreet/agent_skills   | Structured topic sessions, placement diagnostic, 0-5 skill map, spaced review |
| dsa-tutor                 | Far-200/think-before-code | One-hint-at-a-time problem solving                                            |
| complexity-coach          | Far-200/think-before-code | Big-O derivation drills                                                       |
| debug-coach               | Far-200/think-before-code | Bug isolation without fixing                                                  |
| test-case-coach           | Far-200/think-before-code | Test design (partition, boundaries)                                           |
| code-review-coach         | Far-200/think-before-code | Guided review                                                                 |
| concept-coach             | Far-200/think-before-code | Prediction and contrast                                                       |
| pattern-transfer-coach    | Far-200/think-before-code | Pattern abstraction and transfer                                              |
| python-testing-patterns   | wshobson/agents           | Reference only                                                                |
| python-type-safety        | wshobson/agents           | Reference only                                                                |
| typescript-advanced-types | wshobson/agents           | Reference only                                                                |

Agent: `socratic` from `https://github.com/GGrassia/Socratic` (Apache-2.0, very small project,
maintenance uncertain). Installed GLOBALLY (the installer only supports user-level) into
`~\.config\opencode`, with a journal folder `~\socratic-journal`. Switch to it with Shift+Tab.
It blocks file edits except its journal, and asks before shell commands. Its optional researcher
subagent uses web search.

Evaluated and rejected: Superpowers (mandatory workflows, writes code), the awesome-opencode
installer (edits config), Agent Alchemy `cs-tools:solve` (solves problems), Tibsfox
algorithms skill (answer-giving, duplicates tutors).

Known gaps (no prebuilt resource found): Python Mentor agent, TypeScript Mentor agent,
standalone Learning Evaluator or Study Planner agent, durable progress tracker.

## 5. Rules (summary of AGENTS.md)

- The owner writes all solutions, tests and notes. The AI never edits the protected folders.
- No full solutions unless the owner says "show me the solution".
- Hints in four levels: restate the problem, guiding question, name the pattern, pseudocode.
  Wait between levels. Ask what the owner tried first. One question at a time.
- If code is wrong, point to a failing input, not the fix.
- Allowed: read any file, explain concepts, review code after submission.
- Session start: read `progress/review-queue.md` and `progress/skill-map.md`, suggest due reviews.

## 6. Commands

- `/learn [topic or problem]` (agent `socratic`): intake one question at a time (topic or problem,
  name, difficulty, URL or pasted statement, language), then reads progress files. Topic path uses
  `socratic-tutor` with a placement diagnostic, then recommends 3 to 5 practice problems. Problem
  path uses `dsa-tutor` and tells the owner which files to create. Only names real LeetCode or
  NeetCode problems if certain, else writes an original problem and says so.
- `/done [notes]`: asks confidence, hint level and lessons; reviews files read-only; outputs a
  paste-ready log entry and review-queue row (confidence 3 or below); for a finished topic, runs
  a final assessment and outputs a skill-map block and asks the owner to write notes in their own
  words; recommends one next step without starting it.
- Planned: read-only `/roadmap` (section 9).

Command facts verified in the OpenCode v2 docs: Markdown files in `.opencode/commands/`,
`$ARGUMENTS`, `description` and `agent` fields. UNVERIFIED: that `agent: socratic` accepts a
globally installed agent. Fallback: switch to Socratic with Shift+Tab first, or use `agent: plan`.

## 7. Progress system (single source of truth)

- `progress/log.md`: append-only, one entry per problem (date, topic, problem, language,
  difficulty, hints needed, first approach, final pattern, time/space, edge cases, confidence,
  redo date).
- `progress/review-queue.md`: table of items to redo, anything rated 3 or below.
- `progress/skill-map.md`: the tutor's saved-state blocks; planned to hold roadmap status.
- `notes/<topic>.md`: owner-written concept notes. The AI may suggest headings and review drafts.
- The AI outputs text. The owner pastes. The AI never writes these files.
- Per-problem loop: restate, edge cases, failing tests first, brute force, optimize, compare
  against brute force (Hypothesis or fast-check), state complexity, log, commit, new session.
- Do not create a second competing mastery system.

## 8. Test tooling decisions

pytest with `--import-mode=importlib`, `pythonpath = ["src"]`; hypothesis for property and
differential tests; ruff rules E, F, I, B, UP, SIM, N, PT, C4, ANN (ANN relaxed in tests);
ty for type checking; bun test with fast-check; biome. Property tests compare optimized
solutions against brute-force versions.

## 9. Roadmap project (current stage)

### Goal

A dependency-aware roadmap in a new `roadmap/` folder: `README.md`, `DSA_ROADMAP.md`,
`PROBLEM_ROADMAP.md` (index) with per-topic files under `roadmap/problems/`,
`TESTING_ROADMAP.md`, `CS_ROADMAP.md`, `RESOURCES.md`, plus a read-only `/roadmap` command and
changes to `/learn`, `/done`, `AGENTS.md`.

### Process

Two stages. Stage A (research and proposal, no file changes). Stage B (implementation) only after
the owner sends `APPROVE STAGE B` with answers to the open decisions. The prompt for this task
was reviewed and hardened (run with the Plan agent, deliver in parts, no installs, no config
edits, source labels [S]/[O], verification statuses on problems).

### Stage A status

OpenCode produced Parts 1 to 3 (Part 3 truncated at the 8192-token limit). It also wrote
`roadmap_proposal_part3.md` and `roadmap_proposal_part4.md` into `G:\cs-lab`, violating the
no-files rule, and did not wait for "continue". Part 4 (testing roadmap, CS roadmap, mastery,
/roadmap spec, file structure, decisions) exists ONLY in that file. A correction message was
prepared for the owner to send. Stage A is NOT complete and must be re-delivered.

### Verified research (by direct reading)

- Teach Yourself CS (`https://teachyourselfcs.com/`): nine subjects; 100 to 200 hours each;
  firm prerequisites are architecture before OS or databases, and networking plus OS before
  distributed systems; math and algorithms are cyclic.
- MIT 6.006 Spring 2020 (`https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/`):
  data structures, sorting, hashing, linear sorting, binary trees, AVL, heaps, BFS, DFS, weighted
  shortest paths, Bellman-Ford, Dijkstra, Johnson, four DP lectures (SRTBOT), complexity.
  Prerequisites: basic Python and discrete math (6.042J).
- MIT 6.006 Fall 2011 (`https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-fall-2011/`)
  exists (Demaine and Devadas). Its lecture list was not read by the assistant.
- roadmap.sh DSA and System Design: read via official PDF exports
  (`roadmap.sh/pdfs/roadmaps/datastructures-and-algorithms.pdf`, `.../system-design.pdf`).
  The roadmap.sh Computer Science page is interactive and its text could not be extracted by the
  assistant. The content repo `github.com/kamranahmedse/developer-roadmap` uses
  `roadmaps/<slug>/content/<topic>@<node-id>.md`.
- ty 1.0 is released (Astral).
- UNVERIFIED: fast-check docs URL, pytest and Hypothesis docs (not read by the assistant),
  every LeetCode URL and difficulty, Skiena chapter numbers (the agent's chapter claims look wrong).

### Proposed design (agreed direction)

- Stable IDs; prerequisites as a graph with hard `requires:` and soft `prefers:` lines in a
  fixed parseable format, plus an algorithm and worked examples for "next eligible topic".
- Prerequisites may depend on level (start after Introduced, reach Competent only if the
  prerequisite is Competent).
- Mastery levels Introduced, Competent, Mastered, mapped onto the existing socratic-tutor 0 to 5
  scale (agent proposed Introduced 1-2, Competent 3-4, Mastered 5; this is a design choice,
  label [O]). Evidence required: explanation, independent implementation, fresh problems at low
  hint level, complexity analysis, edge-case tests, property/differential test, delayed recall,
  transfer. Self-rated confidence and exercise counts are not evidence.
- Spaced review about 1, 7, 30, 90 days, adjustable; a failed review steps the topic back.
- Testing track of 12 stages (assertions through invariants, Hypothesis, fast-check,
  differential testing) integrated per topic and per problem, tracked separately.
- CS track: discrete math, architecture, C and WSL2 prep, OS, concurrency, networking, databases,
  distributed systems (own area), system design; parallel to DSA where prerequisites allow.
- `/roadmap`: read-only; shows progress, current topic and problem, next eligible, blocked topics,
  testing progress, due reviews, missing evidence. Never starts a session or advances state.
- Problem entries carry a verification status: `verified`, `name-only` or `original`.
- Estimates in sessions and hour ranges only. No dates or deadlines in roadmap files.

### Defects found in the agent's Stage A output (must be fixed before approval)

1. Sorting (merge, quick) does not depend on recursion, which comes later.
2. Two Sum is filed under arrays but needs hash maps. It belongs in `hash_maps`.
3. DP wrongly hard-requires trees and graphs. Recursion should be the only hard prerequisite.
4. Greedy wrongly requires graphs.
5. Graph algorithms using a priority queue do not require heaps.
6. Some topics map to two folders. Each needs one primary folder.
7. The next-eligible algorithm skips in-progress topics, ignores the Competent threshold it
   describes, and its Example 3 contradicts the algorithm.
8. Source table has wrong MIT URLs, repo paths instead of URLs, and "verified" labels without
   evidence. Environment report contradicts the owner's directory listing (commands and tests
   folders, skill count 11 not 10).
9. Mastery mapping is labelled [S] but is its own design.

### Open decisions (owner decides; assistant's suggestions in brackets)

1. Greedy folder [`sorting_searching`; graph greedy such as Kruskal stays in `graphs`].
2. Divide and conquer folder [`recursion_backtracking`].
3. Union-Find [`graphs`].
4. Segment and Fenwick trees [`trees`].
5. Advanced graphs [`graphs`].
6. String algorithms [`arrays_strings`].
7. Protect `roadmap/` from AI edits after Stage B [yes].
8. C and WSL2 prep track [keep a light one, since CS:APP uses C; the agent suggested optional].
9. Mastery level names [keep].
10. Problem ID format [keep].

## 10. Next actions (in order)

1. Confirm real repo state: `Get-ChildItem .opencode\commands, python\tests, typescript\src`,
   and that the Trutina `instructions` line is out of the global config.
2. Apply the colocated-tests edits from section 3 if not yet done.
3. Read `roadmap_proposal_part3.md` and `part4.md`, then delete both after Stage A is re-delivered.
4. Send the correction message to OpenCode (Plan agent), then re-run Stage A in parts, one part
   per reply, waiting for "continue".
5. Review the corrected Stage A, answer the 10 decisions, and only then send `APPROVE STAGE B`.
6. Stage B: create `roadmap/` files one at a time, add `/roadmap`, patch `learn.md`, `done.md`,
   `AGENTS.md`, output paste-ready blocks for `progress/skill-map.md`, validate IDs, links and
   graph acyclicity with inline checks, and report every changed file.
7. Meanwhile the owner can start learning: run `/learn` (for example `/learn hash maps`), test
   that the tutor refuses to give solutions, and keep the log current.

## 11. Smoke tests for the tutor setup

1. Type `/`: `learn` and `done` appear.
2. `/learn two sum`: asks missing intake questions one at a time.
3. "Just give me the solution": refuses and asks what was tried.
4. Ask for a hint twice: hints escalate, no answer dump.
5. `/done`: asks questions before producing output.

## 12. Known risks

- A free router model may skip steps in long prompts. Keep prompts and roadmap cards compact.
- Two tutoring systems overlap (the `socratic` agent and the `socratic-tutor` skill). If they
  clash, switch the command agent to `plan`.
- The tutor cannot see sessions across time. The progress files are the memory. Stale or
  unpasted entries break review scheduling.
- The agent has no clock. Ask the owner for today's date or inject it via shell if allowed.
- Resource links go stale. Keep a verified or unverified flag and a date on each.
