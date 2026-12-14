# CS-LAB

**A personal Computer Science learning laboratory for building deep technical understanding through deliberate practice.**

CS-LAB is a structured environment for studying data structures and algorithms, problem-solving, software testing, and broader Computer Science foundations.

The goal is not to complete as many exercises as possible. The goal is to understand concepts, solve unfamiliar problems independently, write meaningful tests, analyze trade-offs, and retain what has been learned.

> Understand the problem. Design the tests. Develop an approach. Implement it yourself. Analyze the complexity. Review and retain the lesson.

---

## Learning goals

CS-LAB is intended to develop knowledge and practical ability in these areas:

### Data structures and algorithms

- Algorithmic complexity and Big O.
- Arrays, strings, and hash maps.
- Linked lists, stacks, and queues.
- Sorting and searching.
- Recursion and backtracking.
- Trees, heaps, and tries.
- Graphs and graph algorithms.
- Greedy algorithms and dynamic programming.
- Advanced data structures and algorithms.

### Problem-solving

- Breaking unfamiliar problems into smaller parts.
- Understanding constraints and identifying edge cases.
- Recognizing and applying algorithmic patterns.
- Developing a correct brute-force approach.
- Improving solutions and evaluating trade-offs.
- Explaining time and space complexity.
- Transferring knowledge to unfamiliar problems.

### Software testing

- Test structure, assertions, and expected behavior.
- Normal, edge, boundary, and invalid-input cases.
- Test-first development.
- Testing data structures, algorithms, and invariants.
- Property-based testing.
- Differential testing against brute-force implementations.
- Regression testing and reproducible failures.

### Broader Computer Science

The longer-term curriculum includes discrete mathematics, computer architecture, operating systems, networking, database internals, concurrency, distributed systems, and system design. Their order will be determined by the dependency-aware roadmap.

---

## Learning principles

1. **Understanding before implementation.** Clarify the problem and relevant concepts before writing code.
2. **Independent thinking.** Attempt problems yourself before asking for hints.
3. **Testing is part of problem-solving.** Identify useful test cases before implementing an approach.
4. **Start with correctness.** Establish a simple working approach before optimizing.
5. **Understand the trade-offs.** Explain why an approach works and its time and space costs.
6. **Learn from failures.** Investigate failing inputs and incorrect assumptions instead of immediately replacing the code.
7. **Review deliberately.** Revisit concepts and problems to strengthen long-term retention.
8. **Progress through evidence.** Completing an exercise or spending a certain number of hours does not, by itself, demonstrate mastery.

The pace is flexible. Study estimates are planning guidance, not deadlines.

---

## Languages and tools

Python is the primary language. TypeScript is used selectively for transfer practice; not every exercise needs to be implemented twice.

| Area | Language or tool | Purpose |
|---|---|---|
| Primary practice | Python | Algorithm and data-structure implementation |
| Secondary practice | TypeScript | Selected transfer and comparison exercises |
| Python tests | pytest | Example-based and conventional tests |
| Python generated tests | Hypothesis | Property-based and differential testing |
| Python quality | Ruff, ty | Linting, formatting, and type checking |
| TypeScript tests | Bun Test | TypeScript test runner |
| TypeScript generated tests | fast-check | Property-based testing |
| TypeScript quality | Biome | Formatting and linting |

Use the project's existing configuration as the authority for exact commands and tool settings.

---

## Testing workflow

Testing is integrated into each problem rather than postponed until the end of the curriculum.

A typical problem workflow is:

1. Restate the expected behavior and constraints.
2. Identify normal cases, edge cases, and boundary conditions.
3. Write tests before implementation where practical.
4. Develop a straightforward correct approach.
5. Run the tests and investigate failures.
6. Optimize only when there is a reason to do so.
7. Where practical, compare the optimized implementation against a simple brute-force reference using Hypothesis or fast-check.
8. Keep regression tests for bugs that have been found.
9. Explain what the tests establish and what they do not establish.

The testing roadmap will define a progressive sequence of testing skills and connect them to DSA topics and individual problems.

---

## Curriculum and roadmap

The planned roadmap is dependency-aware: it describes topic prerequisites, learning objectives, problem progressions, testing objectives, and possible next steps. It should help answer:

- What topic is ready to study next?
- What prerequisite is still missing?
- What problem should be attempted next?
- Which testing skill should be practised?
- What should be reviewed before progressing?

The planned roadmap area is:

```text
roadmap/
├── README.md
├── DSA_ROADMAP.md
├── PROBLEM_ROADMAP.md
├── problems/
├── TESTING_ROADMAP.md
├── CS_ROADMAP.md
└── RESOURCES.md
```

This is the intended structure, not a claim that these files already exist. The roadmap project is still subject to the owner's explicit approval before implementation.

The curriculum uses external resources as references rather than copying a single roadmap. Planned reference sources include:

- [roadmap.sh — Data Structures and Algorithms](https://roadmap.sh/datastructures-and-algorithms)
- [roadmap.sh — Computer Science](https://roadmap.sh/computer-science)
- [roadmap.sh — System Design](https://roadmap.sh/system-design)
- [MIT OpenCourseWare — Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-fall-2011/)
- [Teach Yourself Computer Science](https://teachyourselfcs.com/)
- [pytest documentation](https://docs.pytest.org/en/stable/)
- [Hypothesis documentation](https://hypothesis.readthedocs.io/en/latest/)
- [fast-check documentation](https://fast-check.dev/docs/introduction/)

The detailed resource mapping and verification status belong in `roadmap/RESOURCES.md` once that file is approved and created.

---

## Progress and review

The progress system is intended to be the single source of truth for learning history and current status.

| File | Responsibility |
|---|---|
| `progress/log.md` | Append-only history of completed learning sessions and problems |
| `progress/review-queue.md` | Items scheduled for review or retry |
| `progress/skill-map.md` | Current topic status and evidence of learning |
| `notes/<topic>.md` | Concept notes written by the learner |

The learning levels are:

- **Introduced:** can explain the central idea and perform basic work with limited guidance.
- **Competent:** can apply the concept to fresh problems, justify complexity, and test the implementation with little guidance.
- **Mastered:** can independently solve unfamiliar or disguised problems, explain correctness and trade-offs, and transfer the concept to new contexts.

Status must be supported by evidence, not only confidence or exercise counts. Reviews are expected to use spaced intervals (approximately 1, 7, 30, and 90 days), adjusted to actual progress.

---

## AI-assisted learning

OpenCode and the project's installed agents and skills support learning as a tutor, coach, and reviewer. The AI is not a replacement for the learner's reasoning or implementation work.

The AI may:

- Explain concepts, complexity, and trade-offs.
- Ask guiding questions and provide progressive hints.
- Help identify useful test cases.
- Review code after the learner submits it.
- Point out failing cases and help investigate bugs.
- Recommend learning and review activities.
- Review learner-written notes.

### Hint progression

Unless the learner explicitly requests the full solution, hints must be given one level at a time:

1. Restate the problem.
2. Ask a guiding question.
3. Name a relevant pattern or data structure.
4. Provide a pseudocode outline.

Wait between levels. Ask what the learner tried first, and ask one question at a time. If code is incorrect, point to a failing case rather than supplying the fix.

### Learning commands

The project context describes these OpenCode commands:

| Command | Intended purpose |
|---|---|
| `/learn` | Start a topic or problem-solving session |
| `/done` | Review a session and prepare progress updates |
| `/roadmap` | Read the roadmap, show progress, reviews, and recommended next steps |

Check `.opencode/commands/` in the working repository to confirm which command files are currently present.

---

## Repository layout

The project context describes this general layout:

```text
CS-LAB/
├── AGENTS.md
├── PROJECT_CONTEXT.md
├── .opencode/
│   └── commands/
├── .agents/
│   └── skills/
├── roadmap/                 # Planned; not yet established
├── python/
│   ├── pyproject.toml
│   └── src/
│       └── lab/
│           └── <topic>/
│               ├── <problem>.py
│               └── test_<problem>.py
├── typescript/
│   ├── package.json
│   ├── tsconfig.json
│   └── src/
│       └── <topic>/
│           ├── <problem>.ts
│           └── <problem>.test.ts
├── progress/
│   ├── log.md
│   ├── review-queue.md
│   └── skill-map.md
└── notes/
    └── README.md
```

Tests are colocated with their corresponding solutions. If a problem needs multiple test files, place them in a `tests/` subfolder within that topic folder, named for the problem. There are no top-level `python/tests` or `typescript/tests` directories under the recorded project decision.

### Fixed topic folders

Use the existing topic folders. Do not rename them or invent a new topic folder without asking the owner.

Python uses `snake_case`; TypeScript uses `kebab-case`.

- `big_o`
- `arrays_strings`
- `hash_maps`
- `linked_lists`
- `stacks_queues`
- `sorting_searching`
- `recursion_backtracking`
- `trees`
- `heaps`
- `graphs`
- `tries`
- `dynamic_programming`

---

## Project rules

The repository's `AGENTS.md` is the authoritative source for operational rules. Key requirements include:

- The learner writes all solution code and tests.
- The learner writes personal concept notes in their own words.
- AI must not create or edit files in `python/src`, `typescript/src`, `progress/`, or `notes/`.
- AI must not provide full solutions unless the learner says: **"show me the solution"**.
- AI must follow the progressive hint system.
- AI may read repository files, explain concepts, and review code after it has been submitted.
- At the start of a learning session, the tutor should read the review queue and skill map and suggest due reviews before new material.

When in doubt, follow `AGENTS.md` and ask the owner rather than silently changing a project rule.

---

## Study schedule

The current study target is approximately **8 hours per week across 5 days**, at a flexible pace.

A suggested allocation is:

| Activity | Weekly time |
|---|---:|
| Concept learning | 3 hours |
| Independent problem-solving | 2 hours |
| Implementation and testing | 2 hours |
| Review and reflection | 1 hour |
| **Total** | **8 hours** |

This is a guide, not a fixed timetable. Spend more time when a concept needs it, and do not advance simply because a planned number of hours has passed.

---

## Long-term outcome

CS-LAB should help develop the ability to understand complex technical concepts, solve unfamiliar problems independently, design meaningful tests, reason about efficiency and correctness, and make sound engineering decisions.

**The measure of progress is what the learner can explain, implement, test, and apply independently—not how quickly a checklist is completed.**
