# CS-LAB

**A personal Computer Science learning lab for building deep technical understanding through deliberate practice.**

The goal is not to finish as many exercises as possible. The goal is to understand concepts, solve unfamiliar problems independently, write meaningful tests, analyze trade-offs, and retain what has been learned.

> Understand the problem. Design the tests. Develop an approach. Implement it yourself. Analyze the complexity. Review and retain the lesson.

---

## How this repo works

- **I write all solutions, tests and notes.** The AI is a tutor, coach and reviewer, never a solver.
- **The roadmap decides what to study next.** Practice problems are chosen live during `/learn` (LeetCode / NeetCode or original) and logged in `progress/log.md`.
- **Progress is evidence-based.** Hours and confidence do not count; explaining, implementing, testing and delayed recall do.
- **Pace is flexible.** About 8 hours per week over 5 days. Estimates are never deadlines.

---

## Stack

| Area                      | Python (primary) | TypeScript (selected transfer practice) |
| ------------------------- | ---------------- | --------------------------------------- |
| Package manager / runtime | uv, Python 3.14  | bun                                     |
| Tests                     | pytest           | bun test                                |
| Property-based tests      | Hypothesis       | fast-check                              |
| Lint / format             | Ruff             | Biome                                   |
| Type checking             | ty               | tsc                                     |

`python/pyproject.toml` and `typescript/package.json` are the authority for exact settings.

### Common commands

```bash
# Python
cd python
uv sync
uv run pytest
uv run ruff check .
uv run ruff format .
uv run ty check

# TypeScript
cd typescript
bun install
bun test
bun run typecheck
bun run lint
```

---

## Repository layout

```text
CS-LAB/
├── AGENTS.md                 # rules the AI tutor must follow (authoritative)
├── PROJECT_CONTEXT.md        # project handoff and decisions
├── .opencode/commands/       # /learn and /done
├── .agents/skills/           # tutor and coach skills (reinstall via skills-lock.json)
├── roadmap/                  # what to learn and in what order (read-only for the AI)
├── python/src/lab/<topic>/   # solutions + tests together
├── typescript/src/<topic>/   # solutions + tests together
├── progress/                 # log.md, review-queue.md, skill-map.md
└── notes/                    # my own concept notes, one file per topic
```

### Solutions and tests live together

```text
python/src/lab/<topic_snake>/<problem_snake>.py
python/src/lab/<topic_snake>/test_<problem_snake>.py
python/src/lab/<topic_snake>/tests/test_<problem_snake>_properties.py   # if more than one test file

typescript/src/<topic-kebab>/<problem-kebab>.ts
typescript/src/<topic-kebab>/<problem-kebab>.test.ts
typescript/src/<topic-kebab>/tests/<problem-kebab>.properties.test.ts   # if more than one test file
```

There are no top-level `python/tests` or `typescript/tests` folders.

### Fixed topic folders

Do not rename these or add new ones without a decision. Python uses `snake_case`, TypeScript uses `kebab-case` (`hash-maps`).

`big_o`, `arrays_strings`, `hash_maps`, `linked_lists`, `stacks_queues`, `sorting_searching`, `recursion_backtracking`, `trees`, `heaps`, `graphs`, `tries`, `dynamic_programming`

---

## Roadmap

The `roadmap/` folder is dependency-aware: every topic lists what it requires and prefers.

| File                         | Contents                                                                                           |
| ---------------------------- | -------------------------------------------------------------------------------------------------- |
| `roadmap/DSA_ROADMAP.md`     | 18 DSA topics (DSA-01 to DSA-19, DSA-14 retired) with folders, prerequisites and learning outcomes |
| `roadmap/TESTING_ROADMAP.md` | 12 testing stages (TEST-01 to TEST-12)                                                             |
| `roadmap/CS_ROADMAP.md`      | Broader CS subjects (CS-01 to CS-11; CS-03 is the DSA roadmap)                                     |
| `roadmap/RESOURCES.md`       | Books, courses and links, each with a verification status                                          |
| `roadmap/README.md`          | Mastery levels, evidence per level, spaced review rules                                            |
| `roadmap/next_eligible.py`   | Computes what to study next from my progress state                                                 |

```bash
python roadmap/next_eligible.py             # continuing / new / blocked topics (needs a STATE block)
python roadmap/next_eligible.py --selftest  # worked examples
python roadmap/next_eligible.py --check     # GRAPH blocks vs topic sections
python roadmap/next_eligible.py --lint      # roadmap rules
```

Resources marked **UNVERIFIED** in the roadmap have not been read yet.

---

## Learning workflow

Each problem follows the same loop:

1. Restate the problem, constraints and expected behavior.
2. List normal, edge and boundary cases.
3. Write failing tests first where practical.
4. Build a simple correct approach (brute force).
5. Optimize only when there is a reason.
6. Compare the optimized version with brute force using Hypothesis or fast-check.
7. State time and space complexity.
8. Log it, commit, and start a fresh session.

---

## AI-assisted sessions (OpenCode)

| Command                                             | Purpose                                                                                                                                             |
| --------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| `/learn [DSA-xx, TEST-xx, CS-xx, topic or problem]` | Start a session. A roadmap ID is treated as a topic: the tutor reads its learning outcomes, runs a placement diagnostic, and teaches with questions |
| `/done [notes]`                                     | Wrap up. Produces a paste-ready log entry, review-queue rows, an updated STATE block, and one recommended next step                                 |

The AI may explain concepts, ask guiding questions, give hints one level at a time, review code **after** I submit it, and point to a failing input instead of the fix.

The AI must not create or edit files in `python/src`, `typescript/src`, `progress/`, `notes/` or `roadmap/`, and must not give a full solution unless I say **"show me the solution"**.

Hint levels, one at a time, waiting between them:

1. Restate the problem.
2. Ask a guiding question.
3. Name the pattern or data structure.
4. Give a pseudocode outline.

`AGENTS.md` is the authoritative source for these rules.

---

## Progress and review

| File                       | Responsibility                                                       |
| -------------------------- | -------------------------------------------------------------------- |
| `progress/log.md`          | Append-only history, one entry per problem                           |
| `progress/review-queue.md` | Items to redo, plus the 7-day delayed recall of every finished topic |
| `progress/skill-map.md`    | Tutor saved state and the Roadmap STATE block                        |
| `notes/<topic>.md`         | Concept notes, written by me in my own words                         |

The AI outputs text and I paste it myself.

The STATE block in `progress/skill-map.md` is what `next_eligible.py` reads:

```text
<!-- STATE:BEGIN -->
DSA-01: Introduced
<!-- STATE:END -->
```

One line per started item, no empty lines, no line means not started.

### Levels

- **Introduced:** can explain the central idea and do basic work with limited guidance.
- **Competent:** applies it to fresh problems, justifies complexity, and tests it with little guidance.
- **Mastered:** solves unfamiliar or disguised problems, explains correctness and trade-offs, and transfers the idea to new contexts.

A failed review lowers a topic one level (never below Introduced) and repeats after 3 days.

---

## Setup notes

- Python tooling lives in `python/` (uv). TypeScript tooling lives in `typescript/` (bun).
- `.agents/` is git-ignored. Reinstall the skills from the sources recorded in `skills-lock.json`.
- `.opencode/commands/` is tracked, so `/learn` and `/done` are versioned with the repo.
- Use a single fixed model for a tutoring session. Routers that switch models between turns lose the thread.

---

**The measure of progress is what I can explain, implement, test and apply independently, not how quickly a checklist is completed.**
