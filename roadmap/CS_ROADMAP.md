# CS Roadmap

11 broader Computer Science subjects (CS-01 through CS-11). CS-03 is the DSA roadmap itself and is not a state ID. Progress tracked in the Roadmap State block in `progress/skill-map.md`.

## Subjects

| CS Subject | Stable ID | Core Resource | Parallel With DSA | Prerequisites |
|------------|-----------|---------------|-------------------|---------------|
| Programming (SICP) | CS-01 | SICP (Harvey 61A lectures) | Anytime | None |
| Computer Architecture | CS-02 | CS:APP (Bryant/O'Hallaron) Ch 1–6 | After DSA-01 | DSA-01 (Introduced) [O] |
| Algorithms & Data Structures | CS-03 | **This IS the DSA roadmap** | — | — |
| Math for CS (Discrete) | CS-04 | MIT 6.042J (Leighton) + Lovász notes | After DSA-01 | DSA-01 (Introduced) [O] |
| Operating Systems | CS-05 | OSTEP (Three Easy Pieces) | After CS-02 | CS-02 (Introduced) [O] |
| Concurrency | CS-06 | OSTEP concurrency chapters (UNVERIFIED) | After CS-05 | CS-05 (Introduced) [O] |
| Computer Networking | CS-07 | Kurose/Ross (Top-Down Approach) | After CS-02 | CS-02 (Introduced) [O] |
| Databases | CS-08 | Red Book (Readings in Database Systems) + CS 186 (Hellerstein) | After CS-05 | CS-05 (Introduced) [O] |
| Languages & Compilers | CS-09 | Crafting Interpreters (Nystrom) | Anytime after DSA-07 | DSA-07 (Introduced) [O] |
| Distributed Systems | CS-10 | DDIA (Kleppmann) + MIT 6.824 | After CS-05, CS-07 | CS-05, CS-07 (Introduced) [O] |
| System Design | CS-11 | roadmap.sh system-design + DDIA | After CS-10 | CS-10 (Introduced) [O] |

**Notes**:
- All CS Core Resource entries are **UNVERIFIED** — not read on teachyourselfcs.com (book chapter ranges, lecture mappings)
- Distributed Systems kept as its own area (CS-10)
- Concurrency (CS-06) separated from OS
- System Design (CS-11) separate from Distributed Systems

---

## Parallelism Rules

- CS-01 (Programming) can start anytime
- CS-02 (Architecture) unlocks after DSA-01 Introduced
- CS-04 (Math) runs parallel with DSA-02 onward
- CS-05 (OS) requires CS-02 Introduced
- CS-06 (Concurrency) requires CS-05 Introduced
- CS-07 (Networking) requires CS-02 Introduced
- CS-08 (Databases) requires CS-05 Introduced
- CS-09 (Compilers) requires DSA-07 Introduced (recursion/trees)
- CS-10 (Distributed Systems) requires CS-05 + CS-07 Introduced
- CS-11 (System Design) requires CS-10 Introduced

---

## C and WSL2 Preparation Track (Optional)

| Track | Purpose | When |
|-------|---------|------|
| C Fundamentals | Implement data structures in C for CS-02/CS-05 | Before/during CS-02 (Architecture) |
| WSL2/Linux Setup | Run xv6, kernel modules for CS-05 | Before CS-05 (OS) |

**Not required for DSA roadmap**. Python is primary; TypeScript for transfer. C only if pursuing CS-02/CS-05 deeply.

---

## Topic Sections (for next_eligible.py cross-check)

Each subject below mirrors the GRAPH block's requires/prefers lines.

### CS-01: Programming (SICP)

requires:
prefers:

### CS-02: Computer Architecture

requires: DSA-01
prefers:

### CS-04: Math for CS (Discrete)

requires: DSA-01
prefers:

### CS-05: Operating Systems

requires: CS-02
prefers:

### CS-06: Concurrency

requires: CS-05
prefers:

### CS-07: Computer Networking

requires: CS-02
prefers:

### CS-08: Databases

requires: CS-05
prefers:

### CS-09: Languages & Compilers

requires: DSA-07
prefers:

### CS-10: Distributed Systems

requires: CS-05 CS-07
prefers:

### CS-11: System Design

requires: CS-10
prefers:

---

## Machine-readable graph (for next_eligible.py)

The following block is the single source of truth for CS prerequisites. `next_eligible.py` merges this with the DSA and TEST graphs. Cross-checked against topic sections above.

```text
<!-- GRAPH:BEGIN -->
requires: CS-01:
requires: CS-02: DSA-01
requires: CS-04: DSA-01
requires: CS-05: CS-02
requires: CS-06: CS-05
requires: CS-07: CS-02
requires: CS-08: CS-05
requires: CS-09: DSA-07
requires: CS-10: CS-05 CS-07
requires: CS-11: CS-10
<!-- GRAPH:END -->
```

- CS-03 is not a state ID (it is the DSA roadmap)
- Every ID referenced exists in one of the three roadmap files (DSA, TEST, CS)
- No prefers lines for CS subjects