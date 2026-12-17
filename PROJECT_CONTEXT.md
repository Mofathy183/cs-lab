# CS-LAB: Project Context and Handoff

Last updated: 2026-12-17
Purpose: let a new session resume exactly where the previous work stopped, without re-deriving
decisions. Read it fully before acting. Anything marked UNVERIFIED is a claim to check, not a fact.

## 0. Instructions for the AI reading this file

- This file is context, not a task. Ask the owner what to continue before doing anything.
- NEVER create or edit files in `python/src`, `typescript/src`, `progress/`, `notes/`. Show text
  and let the owner paste it. (`roadmap/` joins this list after the roadmap is written.)
- Do NOT write any roadmap file until the owner says which batch to write and has switched to the
  Build agent. Drafting happens in the Plan agent (read-only). See section 10 for the process.
- Do not give full solutions to learning problems (see section 5). For engineering tasks such as
  the roadmap, the hint rules do not apply to how documents are written; the file-protection rules
  always apply.
- Flag only BLOCKING errors in reviews (wrong prerequisites, cycles, invented APIs, rule
  violations, false "verified" claims). The owner is short on time and dislikes polish rounds.
- Do not repeat research already listed here. Re-verify only what is marked UNVERIFIED.

## 1. Owner profile, goals and working preferences

- Backend engineer revisiting computer science fundamentals.
- Goal: stronger DSA, problem-solving, complexity analysis, testing, production-quality code,
  then architecture, OS, concurrency, networking, databases, distributed systems, system design.
- Wants AI as a learning partner (tutor, coach, reviewer), never as a solver.
- Studies about 8 hours per week over 5 days. Pace is flexible. Estimates are never deadlines.
- Python is primary. TypeScript is secondary and used selectively for transfer practice.
  Not everything is implemented twice.
- Platform: Windows, PowerShell. Prefers project-local installs. Repo root `G:\CS-LAB`
  (the shell prompt shows `G:\cs-lab`; same folder).
- Practices on LeetCode and NeetCode problems and on topics.
- Working preferences learned during the roadmap work:
  - Wants everything needed "near" them in the repo, not just a link to roadmap.sh.
  - Wants OpenCode to WRITE the approved files, not copy-paste them by hand.
  - Dislikes scope creep and a long setup phase; wants to start learning soon.
  - Does NOT want a problem database in the roadmap (decided 2026-12-17, section 9.3).

## 2. Environment

- Editor/agent: OpenCode v2 (agent reported v2.4.6, UNVERIFIED). Primary agents: Plan (read-only)
  and Build (can write); switch with Tab or Shift+Tab. Skills are discovered from
  `.agents/skills`, `.opencode/skills`, `.claude/skills`.
- Model: Nemotron 3 Ultra 550B through a local FreeLLMAPI router
  (`http://127.0.0.1:31415/v1`, key from env var `FREELLMAPI_API_KEY`). Output limit 8192 tokens
  per reply, so deliverables are split. Avoid the `auto`, `fusion` and `claude-*` slots for
  tutoring (they route to different models per turn).
- `opencode.json` is global only (no project-level one). It disables the built-in `explore` and
  `general` agents. The Trutina `instructions` line was REMOVED by the owner (confirmed).
- Web tools: OpenCode websearch needs `OPENCODE_ENABLE_EXA=1`. Webfetch availability is
  UNVERIFIED.
- Python (`python/`, uv): Python 3.14.x, pytest 9.2, hypothesis 6.173, ruff 0.17.x, ty 1.4.
- TypeScript (`typescript/`, bun): typescript, @types/bun, fast-check ^4.11, biome ^2.6.11.
  `bun test` is the runner.
- Reviewer chat: draft files are also reviewed in a claude.ai Project ("CS-Lab"), which can run
  small Python checks in a sandbox (not in the owner's repo).

## 3. Repository state (verified from owner's listings, 2026-12-14 to 2026-12-17)

Root `G:\CS-LAB`:

- `AGENTS.md`; `.opencode/commands/learn.md` and `done.md` exist (confirmed).
- `.agents/skills/` (11 installed skills, section 4).
- `progress/`: `log.md`, `review-queue.md`, `skill-map.md` (all empty templates, no learning yet).
- `notes/`: `README.md`; one file per topic is written by the owner.
- `python/`: `pyproject.toml`, `src/lab/<topic>/` with `__init__.py`.
- `typescript/`: `package.json`, `tsconfig.json`, `biome.json`, `src/<topic-kebab>/` (12 empty folders).
- `roadmap/`: EXISTS. It currently holds only `DSA_ROADMAP.md`, the FIRST DRAFT the owner pasted
  by hand (bold `**requires:**` lines, old graph summaries). It will be OVERWRITTEN by the final
  version in Stage B.
- `python/tests` and `typescript/tests` do not exist (colocated layout, done).
- Git: whether a baseline commit exists is UNKNOWN. Recommend `git add -A; git commit -m "baseline"`
  before Build writes anything.

Fixed DSA topic folders (do not rename or add without asking):
`big_o, arrays_strings, hash_maps, linked_lists, stacks_queues, sorting_searching,
recursion_backtracking, trees, heaps, graphs, tries, dynamic_programming`.
Python uses snake_case; TypeScript uses kebab-case (`hash-maps`).

Colocated tests (decided and applied): Python `python/src/lab/<topic>/<problem>.py` with
`test_<problem>.py` in the same folder; TypeScript `typescript/src/<topic>/<problem>.ts` with
`<problem>.test.ts`. Several test files for one problem go flat in a `tests/` subfolder of the
topic folder (AGENTS.md example `tests/test_two_sum_properties.py`). `pyproject.toml` already has
`testpaths = ["src"]`, `pythonpath = ["src"]`, `--import-mode=importlib` and ruff per-file ignores
for `**/test_*.py` and `**/tests/**`. Use absolute imports in tests, e.g.
`from lab.arrays_strings.two_sum import two_sum`.

KNOWN ISSUE TO CHECK: the copies of `AGENTS.md` and `learn.md` attached to the Project show stray
asterisks where underscores belong (`<topic*snake>`, `test*<problem_snake>.py`). Likely a markdown
copy artifact, but open the real files and fix them if present. The tutor may otherwise misread
test file names.

## 4. Installed resources

Project-local skills (`.agents/skills`, `npx skills add ...`, 11 confirmed): socratic-tutor
(janestreet/agent_skills; placement diagnostic, 0-5 skill map, spaced review), dsa-tutor,
complexity-coach, debug-coach, test-case-coach, code-review-coach, concept-coach,
pattern-transfer-coach (all Far-200/think-before-code), python-testing-patterns,
python-type-safety, typescript-advanced-types (wshobson/agents; reference only).

Agent: `socratic` (GGrassia/Socratic, Apache-2.0, small project), installed GLOBALLY into
`~\.config\opencode`, journal in `~\socratic-journal`. It blocks file edits except its journal.

Evaluated and rejected: Superpowers, awesome-opencode installer, Agent Alchemy `cs-tools:solve`,
Tibsfox algorithms skill (they solve problems or edit config). Known gaps: Python Mentor agent,
TypeScript Mentor agent, durable progress tracker (the roadmap work fills the last one).

## 5. Rules (summary of AGENTS.md)

- The owner writes all solutions, tests and notes. The AI never edits the protected folders.
- No full solutions unless the owner says "show me the solution".
- Hints in four levels: restate, guiding question, name the pattern, pseudocode. Wait between
  levels. Ask what the owner tried first. One question at a time.
- If code is wrong, point to a failing input, not the fix.
- Allowed: read any file, explain concepts, review code after submission.
- Session start: read `progress/review-queue.md` and `progress/skill-map.md`, suggest due reviews.

## 6. Commands

- `/learn [topic or problem]` (agent `socratic`): intake one question at a time, reads progress
  files, then topic path (`socratic-tutor`, placement diagnostic, 3 to 5 practice problems chosen
  live, only real LeetCode/NeetCode names if certain, else original) or problem path (`dsa-tutor`,
  tells the owner which files to create).
- `/done [notes]`: asks confidence, hint level, lessons; reviews files read-only; outputs a
  paste-ready log entry and a review-queue row (confidence 3 or below); for a finished topic runs
  a final assessment, outputs a skill-map block and asks the owner to write notes in own words;
  recommends one next step without starting it.
- Planned (Stage B): read-only `/roadmap` as `.opencode/commands/roadmap.md` with `agent: plan`;
  its text must name the exact command that runs `next_eligible.py`. UNVERIFIED: that
  `agent: socratic` accepts a globally installed agent (fallback: switch with Shift+Tab, or
  `agent: plan`).

## 7. Progress system (single source of truth)

- `progress/log.md`: append-only, one entry per problem.
- `progress/review-queue.md`: table of items to redo (rated 3 or below, plus the 7-day recall of
  every finished topic, see 9.4).
- `progress/skill-map.md`: tutor saved-state blocks plus the Roadmap State block (9.4).
- `notes/<topic>.md`: owner-written concept notes; the AI may suggest headings and review drafts.
- The AI outputs text; the owner pastes; the AI never writes these files.
- Per-problem loop: restate, edge cases, failing tests first, brute force, optimize, compare with
  brute force (Hypothesis or fast-check), state complexity, log, commit, new session.
- Do not create a second competing mastery system.

## 8. Test tooling decisions

pytest `--import-mode=importlib`, `pythonpath = ["src"]`; hypothesis for property and differential
tests; ruff rules E, F, I, B, UP, SIM, N, PT, C4, ANN (ANN relaxed in tests); ty for type
checking; bun test with fast-check; biome. `pytest-cov` is a NEW dependency, wanted for TEST-09:
the owner runs `uv add --dev pytest-cov` himself (do not edit `pyproject.toml`). A custom pytest
marker such as `regression` must be registered in `pyproject.toml`
`[tool.pytest.ini_options].markers`.

## 9. Roadmap project: what happened and what was decided

### 9.1 Stage A (research and proposal): COMPLETE

OpenCode (Plan agent) delivered Parts 1 to 4 after several correction rounds; it wrote no files in
the final run (an earlier Build-agent run wrote stray `roadmap_proposal_part3/4.md` files; the
owner confirmed they should not be relied on). Defects found and fixed during review: sorting vs
recursion, Two Sum placement, DP and greedy prerequisites, heaps vs priority queues, double-folder
topics, wrong next-eligible algorithm and examples, wrong source labels, a heap-sort dependency
cycle, a weak validator, hidden problem prerequisites, invented tool APIs.

Verified research (read directly): Teach Yourself CS (nine subjects), MIT 6.006 F2011 and S2020
(lecture titles only), roadmap.sh DSA sample node `algorithmic-complexity` (content read).
roadmap.sh DSA/CS/System Design content: directory listings only. UNVERIFIED: pytest, Hypothesis,
fast-check docs, book chapter ranges, every LeetCode number and difficulty, node IDs not in the
DSA file's `[S]` list (marked UNVERIFIED there).

### 9.2 Stage B approved with these decisions (owner sent APPROVE STAGE B, scope "everything")

1. No DSA-20 topic. 2. Flat `tests/` layout. 3. `pytest-cov` yes, owner runs the uv command.
4. Protect `roadmap/` after Stage B. 5. Keep mastery level names (Introduced, Competent,
Mastered). 6. (Problem ID format: now moot.) 7. DSA-19 (merge/quick sort) is a separate topic.
8. Heaps requires Trees. 9. Trees requires DSA-06 (reason: binary search). 10. Concurrency and
System Design are separate CS subjects. 11. Folder placements as in the DSA table; C and WSL2 prep
is a light optional track. 12. Every finished topic queues a 7-day delayed-recall review.

### 9.3 Scope change on 2026-12-17: NO PROBLEM FILES

The owner does not want the roadmap to be a problem database. Dropped (never written to disk):
`PROBLEM_ROADMAP.md`, the `problems/` folder, `PROB-...` IDs, the problem prerequisite rule,
problem verification statuses, the cross-topic problem list. Practice problems are chosen live by
`/learn` and logged in `progress/log.md`. Draft problem files DSA-01 to DSA-05 and the pending
batch-5 corrections are obsolete.

KEPT: `DSA_ROADMAP.md`, `TESTING_ROADMAP.md`, `CS_ROADMAP.md`, `RESOURCES.md`, `README.md`,
`next_eligible.py`, the `/roadmap` command, patches for `learn.md`, `done.md`, `AGENTS.md`, and
the Roadmap State block.

### 9.4 Final design

DSA topics (18 active; DSA-14 retired and never reused; stable IDs). Folder in brackets.

```text
DSA-01 Complexity & Big-O [big_o]            requires: -            prefers: -
DSA-02 Arrays & Strings [arrays_strings]     requires: 01           prefers: -
DSA-03 Hash Maps & Sets [hash_maps]          requires: 01           prefers: 02
DSA-04 Linked Lists [linked_lists]           requires: 01           prefers: 02
DSA-05 Stacks & Queues [stacks_queues]       requires: 01           prefers: 04
DSA-06 Sorting & Searching basic             requires: 01,02,04     prefers: 03
       [sorting_searching] (incl. counting/radix sort)
DSA-07 Recursion, Backtracking, D&C          requires: 01           prefers: 04,06
       [recursion_backtracking]
DSA-08 Trees & BSTs [trees]                  requires: 04,06,07     prefers: -
DSA-09 Heaps & Priority Queues [heaps]       requires: 06,08        prefers: -
DSA-10 Graphs [graphs] (Prim, not Kruskal)   requires: 05,07,08     prefers: 09
DSA-11 Tries [tries]                         requires: 03,08        prefers: -
DSA-12 Dynamic Programming                   requires: 07           prefers: 08,10
       [dynamic_programming]
DSA-13 Greedy [sorting_searching]            requires: 01,07        prefers: 06
DSA-15 Union-Find [graphs] (Kruskal)         requires: 10           prefers: -
DSA-16 Segment/Fenwick Trees [trees]         requires: 08,06        prefers: -
DSA-17 Advanced Graph [graphs]               requires: 10,09,15     prefers: -
DSA-18 String Algorithms [arrays_strings]    requires: 02,03        prefers: -
       (incl. variable-size sliding window)
DSA-19 Efficient Comparison Sorts            requires: 01,02,04,07  prefers: 06
       [sorting_searching] (merge, quick)
```

Testing stages (TEST-01..12, test stages require only test stages; DSA topics appear only as
integration points; differential testing does NOT depend on DSA-08):
01 -; 02:01; 03:02; 04:03; 05:03; 06:03; 07:05; 08:04; 09:08; 10:04; 11:05,06; 12:07,08.
Titles: fundamentals, structure/fixtures, edge/boundary, TDD, Hypothesis, fast-check, differential
vs brute force, DS/algorithm invariants, coverage, regression, randomised/reproducibility,
invariants/metamorphic/stateful.

CS subjects (CS-03 is the DSA roadmap itself and is never a state ID):
CS-01 Programming (SICP): -; CS-02 Architecture: DSA-01; CS-04 Discrete math: DSA-01;
CS-05 OS: CS-02; CS-06 Concurrency: CS-05; CS-07 Networking: CS-02; CS-08 Databases: CS-05;
CS-09 Languages & Compilers: DSA-07; CS-10 Distributed Systems: CS-05, CS-07;
CS-11 System Design: CS-10. Optional light C and WSL2 prep track before CS-02 and CS-05.

Mastery: Introduced (socratic 1-2), Competent (3-4), Mastered (5). This mapping is the project's
own design [O]. Evidence (never hours or self-rating): explain in own words, independent
implementation, 3 unseen problems at low hint level for Competent, complexity derivation,
edge-case tests, a property test for Competent and property plus differential for Mastered,
delayed recall, notes write-up. TypeScript transfer is optional per topic.

Spaced review: only the 7-day delayed recall is queued automatically (by `/done`, as a row in
`progress/review-queue.md`); items rated 3 or below also queue a redo (date set by the tutor). The
1, 30 and 90-day rows are optional self-reviews. A failed review lowers the topic one level (never
below Introduced) and repeats at 3 days.

Roadmap State block in `progress/skill-map.md` (owner pastes it from `/done` output):

```text
<!-- STATE:BEGIN -->
DSA-01: Mastered
TEST-01: Competent
<!-- STATE:END -->
```

One line per started item, no empty lines, no line = not started, IDs DSA-/TEST-/CS- only.

`next_eligible.py` (stdlib only, Python 3.14): merges the three GRAPH blocks (each file has a
```` ```text ```` block between `<!-- GRAPH:BEGIN -->` and `<!-- GRAPH:END -->`, lines like
`requires: DSA-02: DSA-01`) and cross-checks them against each topic's plain `requires:` /
`prefers:` lines; reads ONLY the STATE block; validate_state (a topic at Introduced needs its
requires at Introduced or above; at Competent or Mastered it needs them at Competent or above;
reject unknown IDs and bad level names); then next-eligible: `continuing` (in the state, not
Mastered), `new_starts`, `blocked_from_competent`, each sorted by number of `prefers` present in
the state (descending), then ID; JSON output. Flags: `--selftest`, `--check`, `--lint` (IDs,
merged graph, cross-checks, fixed folder names, no dates in roadmap files).
Verified by running (reviewer sandbox): merged graph has 40 IDs (18 DSA, 12 TEST, 10 CS), no
duplicates, no unknown references, no cycles even with `prefers` counted, and the README example
state block validates. Expected examples: state {DSA-01 Introduced} gives continuing [DSA-01],
new [02,03,04,05,07]; {DSA-01 Competent, DSA-02 Introduced, DSA-04 Introduced} gives continuing
[04,01,02], new [03,05,07,06]; for the valid state {01 Mastered, 02,04,05,06,07,08 Competent,
10 Introduced} continuing is [07,04,05,02,06,08,10] and new is [12,03,13,19,09,15,16], blocked {}.

### 9.5 File status

| File | Status |
|---|---|
| `roadmap/DSA_ROADMAP.md` | Final text approved (in the Plan session). On disk: OLD first draft. At write time change DSA-01 to plain `requires:` / `prefers:` lines. |
| `roadmap/README.md` | Drafted with edits R1-R8 (base text plus edit passages). Pending: remove PROBLEM_ROADMAP / problems / PROB-ID / problem-rule references; add "practice problems are chosen live by /learn". |
| `roadmap/TESTING_ROADMAP.md` | Drafted with T1-T5, graph block included. Pending: remove problem names (3Sum, LRU Cache) from integration points. |
| `roadmap/CS_ROADMAP.md` | Drafted with C1 and a graph block. Resources marked UNVERIFIED. |
| `roadmap/RESOURCES.md` | Drafted with C1, C2, P4. Titled "Resources (verification status per row)". |
| `roadmap/next_eligible.py` | NOT drafted yet. |
| `.opencode/commands/roadmap.md` | NOT drafted yet. |
| patches for `learn.md`, `done.md`, `AGENTS.md` | NOT drafted yet (old to new blocks; `/done` must output the STATE block; `/learn` may run the script). |
| initial STATE block for `progress/skill-map.md`, `uv add --dev pytest-cov` | NOT drafted yet (paste-ready text only). |
| `PROBLEM_ROADMAP.md`, `problems/*` | DROPPED. |

Optional edits NOT applied (owner's call, low priority): DSA-13 requires only DSA-01; remove
"Euler tour + RMQ" from DSA-17; trim DSA-08 reason to binary search; CS-04 "parallel with DSA-02
onward" wording; RESOURCES node-ID placeholders. The drafts of README, TESTING, CS and RESOURCES
exist as base text plus edit passages: have the agent print each as ONE final merged file before
Build writes it.

### 9.6 Writing process and checks

1. Draft in the Plan agent, 1 to 2 files per reply, delivered in the SAME reply (the agent tends to
   announce the next batch without delivering it). The agent keeps a write-time edits ledger.
2. The reviewer checks each draft (graphs by script, labels, rules) and reports only blocking errors.
3. When everything is approved: baseline git commit, switch to Build, tell it to copy approved
   text verbatim, a few files per batch, ONLY inside `roadmap/`, `.opencode/commands/` and
   `AGENTS.md`.
4. After each batch run:
   `git status`; `git diff --name-only | Select-String 'python/src|typescript/src|progress|notes'`
   (must print nothing); `Select-String roadmap\DSA_ROADMAP.md -Pattern '\*\*requires'` (nothing);
   `Select-String roadmap\TESTING_ROADMAP.md -Pattern '_property.py'` (must match; chat views can
   eat underscores); count `GRAPH:BEGIN` / `GRAPH:END` (one each per file); check code fences are
   balanced. If Build mangles a file, paste the approved text manually.
5. After `next_eligible.py` is written, run `--selftest`, `--check`, `--lint` on the repo and keep
   the output.
6. `progress/` and `notes/` changes are paste-ready text only.

## 10. Where we are right now (2026-12-17)

Stage A is complete. Stage B is approved but nothing has been written except the old DSA draft.
OpenCode's last delivered output was draft batch 5 (problem files DSA-04 and DSA-05), which is now
obsolete. The owner has NOT yet sent the scope-change message below (nor the older batch-5
corrections). The owner started to worry about time and chose to finish the full roadmap anyway,
minus the problem files, which removes about six draft batches. The owner can start `/learn` at
any time; the roadmap is not required for learning.

## 11. Next actions (in order)

1. Send this to OpenCode (Plan agent):

```text
Scope change. Drop the problem files entirely: no problems/ folder, no PROBLEM_ROADMAP.md, no
PROB-... IDs, no problem Prerequisite Rule, no problem verification statuses, no cross-topic
problem list. Practice problems are chosen live by /learn (LeetCode/NeetCode) and logged in
progress/log.md. Discard the problem drafts (DSA-01 to DSA-05) and the pending batch 5 corrections.

Re-send ONLY these edits (old -> new), nothing else:
README.md: remove PROBLEM_ROADMAP.md and problems/ from the structure tree and the file table;
remove PROB-DSA-XX-NN from "Stable IDs"; remove the problem Prerequisite Rule and the problem
Verification convention; add one line: "Practice problems are chosen live by /learn and logged in
progress/log.md."
TESTING_ROADMAP.md: integration points name topics only (remove "3Sum", "LRU Cache" and any other
problem names).
DSA_ROADMAP.md (ledger, apply at write time): DSA-01 uses plain "requires:" / "prefers:" lines.
No other pending edits.

Then deliver next_eligible.py in the SAME reply, per the earlier spec, with these changes:
--lint no longer checks problem files; it checks IDs, the merged graph, the cross-check between
GRAPH blocks and topic sections, folder names from the fixed list, and no dates in roadmap files.
Do not announce the next batch without delivering it. If you reach the output limit, stop after a
COMPLETE file and wait for "continue".
```

2. Paste the reply into the reviewer chat: the script is run against the real graph and the
   self-tests. Fix only blocking errors.
3. Remaining drafts, one or two per reply: `.opencode/commands/roadmap.md`; patches for
   `learn.md`, `done.md`, `AGENTS.md` as exact old to new blocks; the initial STATE block and the
   `uv add --dev pytest-cov` command.
4. Ask the agent to print the final merged text of README, TESTING, CS and RESOURCES once.
5. Baseline commit, switch to Build, write in batches (order: `DSA_ROADMAP.md`, `README.md`,
   `TESTING_ROADMAP.md`, `CS_ROADMAP.md`, `RESOURCES.md`, `next_eligible.py`, `roadmap.md`
   command, then the three patches) with the checks in 9.6.
6. Owner pastes the STATE block and pytest-cov command, fixes the asterisk issue in `AGENTS.md`
   and `learn.md` if present, then starts `/learn` (suggested first topic DSA-01; the placement
   diagnostic will skip what the owner knows).

## 12. Smoke tests for the tutor setup

1. Type `/`: `learn` and `done` appear (confirmed present on disk).
2. `/learn two sum`: asks missing intake questions one at a time.
3. "Just give me the solution": refuses and asks what was tried.
4. Ask for a hint twice: hints escalate, no answer dump.
5. `/done`: asks questions before producing output.

## 13. Known risks and lessons

- The free router model skips steps in long prompts and announces the next batch without
  delivering it. Keep prompts compact and say "deliver in the SAME reply".
- It asserts verification it did not do, hand-traces graph algorithms wrongly, and invents tool
  APIs (for example `fc.model`, `test.regression`; both UNVERIFIED). Verify graphs by script and
  label anything unread UNVERIFIED.
- Pasting drafts through a chat view can eat underscores and code fences. Check files after
  writing; do not trust the pasted copy.
- The approved drafts live only in the OpenCode session context and the review chat. If the
  OpenCode session is lost, ask the agent to regenerate from section 9.4.
- Two tutoring systems overlap (the `socratic` agent and the `socratic-tutor` skill). If they
  clash, switch the command agent to `plan`.
- The tutor cannot see sessions across time. The progress files are the memory; unpasted entries
  break review scheduling.
- The agent has no clock. Give it today's date or have `/done` ask for it.
- Resource links go stale. Keep a verified or unverified flag on each.
