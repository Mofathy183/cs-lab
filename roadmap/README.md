# CS-LAB Roadmap

This folder contains the learning roadmap for the CS-LAB repository. It defines what to learn, in what order, and how progress is tracked.

## Structure

```
roadmap/
├── README.md                 # This file
├── DSA_ROADMAP.md            # 18 DSA topics with prerequisites and learning outcomes
├── TESTING_ROADMAP.md        # 12 testing stages with objectives and tools
├── CS_ROADMAP.md             # 11 broader CS subjects
├── RESOURCES.md              # Resources (verification status per row)
├── next_eligible.py          # Computes next eligible topics from state
```

## How to Use

### Read-only navigation
```
/roadmap
```
Shows overall progress, current topic/problem, next eligible topics, recommended problems, blocked topics, testing progress, due reviews, and mastery evidence gaps. Never writes files.

### Start a session
```
/learn [topic-or-problem]
```
Begins a learning session. Reads `progress/review-queue.md` and `progress/skill-map.md`, suggests due reviews, shows next eligible topics, then starts a `socratic-tutor` (topic) or `dsa-tutor` (problem) session.

### End a session
```
/done [notes]
```
Wraps up. Asks for confidence, hint level, what you'd do differently. Gives paste-ready log entry for `progress/log.md`, review-queue row if confidence ≤3, skill-map block if topic finished, and recommends one next step. Never writes progress files.

### Roadmap State
Your progress lives in `progress/skill-map.md` as a **Roadmap State block** (see below). The `next_eligible.py` script reads only this block.

---

## Mastery Levels ↔ Socratic-Tutor 0–5 Scale

| Roadmap Level | Socratic-Tutor Subskill Level | Observable Evidence |
|---------------|-------------------------------|---------------------|
| **Introduced** | 1 (heard of it) – 2 (can follow along) | Can explain concept in own words; follows worked example; identifies pattern in new problem |
| **Competent** | 3 (can do with help) – 4 (can do independently) | Implements from scratch without reference; derives complexity; designs test cases; solves 3 unseen problems at low hint level |
| **Mastered** | 5 (can teach it / handle edge cases) | Explains to another learner; handles adversarial variants; recognizes anti-patterns; transfers to new domain |

**Critical**: Mastery is **never awarded for finishing a topic or logging hours**. Self-rated confidence is a signal, not evidence.

### Evidence Checklist per Level

| Evidence Type | Introduced | Competent | Mastered |
|---------------|------------|-----------|----------|
| Conceptual understanding | Explain in 2 sentences | Write `notes/<topic>.md` draft | Answer adversarial questions |
| Independent implementation | With reference | From memory + tests | From memory, handles edge cases |
| Problem-solving | 1 guided problem | 3 unseen problems at low hint level | 5+ including variants |
| Complexity analysis | State Big-O | Derive from code | Derive + stress-test degenerate |
| Edge-case testing | List 3 cases | Write parametrized tests | Property-based + differential |
| Property/differential testing | N/A | 1 property test | Multiple + stateful |
| Delayed recall (7 days) | Recognize | Re-derive | Teach |
| Transfer (TypeScript) | N/A | **Optional per topic** | **Optional per topic** |
| Notes write-up | Outline only | Complete `notes/<topic>.md` | Polished, reviewable |

---

## Spaced Repetition Schedule

| Interval | Action | Failure Steps Back |
|----------|--------|-------------------|
| 1 day | Quick recap (5 min): re-state invariant, re-derive complexity | — (optional self-review; you add to queue if wanted) |
| 7 days | Solve 1 cousin problem (pattern-transfer-coach) | **Queued automatically by /done**: lowers the topic one level (never below Introduced) and the review repeats at 3 days |
| 30 days | Re-implement core DS/algorithm from memory | Lowers the topic one level (never below Introduced) and the review repeats at 3 days (optional self-review) |
| 90 days | Teach concept to rubber duck / write blog note | Lowers the topic one level (never below Introduced) and the review repeats at 3 days (optional self-review) |

**Every finished topic** queues a 7-day delayed-recall review (recorded in `progress/review-queue.md` by `/done`). Items rated ≤3 also go to the review queue (redo date set by the tutor). The 1, 30 and 90-day rows are **optional self-reviews** that you add to the queue yourself if you want them.

---

## Roadmap State Block Format (example only)

In `progress/skill-map.md`, your DSA/Testing/CS progress is recorded as a machine-readable block between markers.

```markdown
<!-- STATE:BEGIN -->
DSA-01: Mastered
DSA-02: Competent
DSA-03: Introduced
DSA-04: Competent
DSA-05: Competent
DSA-06: Competent
DSA-07: Competent
DSA-08: Competent
DSA-10: Introduced
TEST-01: Competent
TEST-02: Competent
TEST-03: Competent
TEST-04: Competent
TEST-05: Introduced
CS-01: Introduced
CS-02: Introduced
<!-- STATE:END -->
```

- One line per started item: `ID: Level` where Level ∈ {Introduced, Competent, Mastered}
- No empty lines; no line = not started
- IDs: DSA-XX, TEST-XX, CS-XX only (CS-03 is never a state ID)
- DSA-14 is retired; never appears
- The block is the **single source of truth** for `next_eligible.py` and `/roadmap`
- You edit this block by pasting the updated block **from /done output** (/roadmap is read-only)

---

## Protected Folders

After Stage B, the following folders are **protected** (AI never edits; user pastes):
- `python/src/`
- `typescript/src/`
- `progress/`
- `notes/`
- `roadmap/`

---

## Conventions

- **Stable IDs**: DSA-XX, TEST-XX, CS-XX never change or get reused
- **Sources**: `[S]` = source says it; `[O]` = own design. Unread items marked **UNVERIFIED**.
- **No dates/deadlines** in roadmap files. Estimates in sessions/hours only.
- Practice problems are chosen live by /learn and logged in progress/log.md.

---

## Quick Reference: Topic → Folder Mapping

| Topic | Python Folder | TypeScript Folder |
|-------|---------------|-------------------|
| DSA-01 | `big_o` | `big-o` |
| DSA-02 | `arrays_strings` | `arrays-strings` |
| DSA-03 | `hash_maps` | `hash-maps` |
| DSA-04 | `linked_lists` | `linked-lists` |
| DSA-05 | `stacks_queues` | `stacks-queues` |
| DSA-06 | `sorting_searching` | `sorting-searching` |
| DSA-07 | `recursion_backtracking` | `recursion-backtracking` |
| DSA-08 | `trees` | `trees` |
| DSA-09 | `heaps` | `heaps` |
| DSA-10 | `graphs` | `graphs` |
| DSA-11 | `tries` | `tries` |
| DSA-12 | `dynamic_programming` | `dynamic-programming` |
| DSA-13 | `sorting_searching` | `sorting-searching` |
| DSA-15 | `graphs` | `graphs` |
| DSA-16 | `trees` | `trees` |
| DSA-17 | `graphs` | `graphs` |
| DSA-18 | `arrays_strings` | `arrays-strings` |
| DSA-19 | `sorting_searching` | `sorting-searching` |

---

## Files in This Directory

| File | Purpose |
|------|---------|
| `DSA_ROADMAP.md` | 18 topics with prerequisites, learning outcomes, source refs |
| `TESTING_ROADMAP.md` | 12 testing stages, objectives, tools, DSA integration |
| `CS_ROADMAP.md` | 11 broader CS subjects, parallelism rules |
| `RESOURCES.md` | Resources (verification status per row) |
| `next_eligible.py` | Computes next eligible topics from State block |
```