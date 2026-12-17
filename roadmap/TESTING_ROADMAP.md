# Testing Roadmap

12 stages from fundamentals to invariant-based testing. Integrated with DSA topics; progress tracked separately in the Roadmap State block.

## Stages

| Stage ID | Title | Objectives | Prerequisites | DSA Integration Points | Python Tools | TypeScript Tools |
|----------|-------|------------|---------------|------------------------|--------------|------------------|
| TEST-01 | Testing Fundamentals & Assertions | Write basic assertions; understand test anatomy (AAA); run pytest/bun test | — | DSA-01 (complexity functions) | `assert`, `pytest.raises` | `expect`, `test` |
| TEST-02 | Test Structure & Organization | Organize tests in modules; fixtures for setup/teardown; naming conventions | TEST-01 | DSA-02 (array functions) | `@pytest.fixture`, `conftest.py` | `beforeEach`, `afterEach` |
| TEST-03 | Normal, Edge, Boundary, Invalid Inputs | Partition input space; identify boundaries; test preconditions | TEST-02 | DSA-02, DSA-03 (basic ops) | `@pytest.mark.parametrize` | `test.each` |
| TEST-04 | Test-First Development (TDD) | Red-Green-Refactor cycle; write failing test before implementation | TEST-03 | DSA-04 (linked list ops) | `pytest --tb=short` | `bun test --watch` |
| TEST-05 | Property-Based Testing with Hypothesis | Define strategies; `@given` vs `@example`; shrinking basics | TEST-03 | DSA-02 (arrays), DSA-03 (hash maps) | `hypothesis.strategies`, `@settings` | N/A |
| TEST-06 | Property-Based Testing with fast-check | Arbitraries; shrinking; basic properties | TEST-03 | DSA-02, DSA-03 | N/A | `fc.assert`, `fc.*` (UNVERIFIED) |
| TEST-07 | Differential Testing vs Brute-Force | Implement naive version; compare on random inputs; find discrepancies | TEST-05 | DSA-02, DSA-03, DSA-06 | `hypothesis` + brute-force impl | `fast-check` + brute-force impl |
| TEST-08 | Testing Data Structures & Algorithms | Test invariants (BST property, heap property, graph connectivity); generics | TEST-04 | DSA-08, DSA-09, DSA-10 | Custom invariants as functions | Generic test utilities |
| TEST-09 | Test Quality & Coverage | Mutation testing intuition; branch vs line coverage; meaningful assertions | TEST-08 | All DSA topics | `pytest-cov` (new dep), `--cov-fail-under` | `bun test --coverage` |
| TEST-10 | Regression Testing | Preserve minimal failing input; label regression tests; CI integration | TEST-04 | Any fixed bug | `@pytest.mark.regression` (register in pyproject.toml) | `test.regression` (UNVERIFIED) |
| TEST-11 | Randomised Testing & Reproducibility | Seed control; deterministic shrinking; flaky test detection | TEST-05, TEST-06 | All randomized algos | `hypothesis.settings(derandomize=True)` | `fc.configureGlobal({seed: ...})` (UNVERIFIED) |
| TEST-12 | Testing Correctness & Invariants | Formalize invariants as properties; metamorphic testing; model checking | TEST-07, TEST-08 | DSA-12 (DP), DSA-10 (graph) | `hypothesis.stateful` (UNVERIFIED) | `fc.model` (UNVERIFIED) |

**Key sequencing notes**:
- TEST-05/06 (PBT) before TEST-08 so differential testing (TEST-07) is available for DSA-02 (arrays), DSA-03 (hash maps), DSA-06 (sorting)
- TEST-07 does **not** depend on DSA-08 (trees). Integration points: DSA-02, DSA-03, DSA-06.
- TEST-09 (Coverage) after DS/Algo invariant testing
- `pytest-cov` is a new dependency; add with `uv add --dev pytest-cov`
- Register `@pytest.mark.regression` in `pyproject.toml` under `[tool.pytest.ini_options].markers`

---

## Test File Layout (Colocated, Flat)

Tests live next to solutions. No top-level `tests/` folders.

### Python (`python/src/lab/<topic_snake>/`)
```
<problem_snake>.py                    # solution
test_<problem_snake>.py               # unit tests
tests/
  test_<problem_snake>_property.py    # Hypothesis properties
  test_<problem_snake>_differential.py # vs brute-force
  test_<problem_snake>_regression.py  # preserved failing cases
```

### TypeScript (`typescript/src/<topic-kebab>/`)
```
<problem-kebab>.ts                    # solution
<problem-kebab>.test.ts               # unit tests
tests/
  <problem-kebab>.property.test.ts    # fast-check properties
  <problem-kebab>.differential.test.ts # vs brute-force
  <problem-kebab>.regression.test.ts  # regression cases
```

**Flat `tests/`** (matches AGENTS.md example). If a problem accumulates many test files, revisit.

---

## Tracking Testing Progress

In `progress/skill-map.md`, under the Roadmap State block:

```markdown
<!-- STATE:BEGIN -->
...
TEST-01: Competent
TEST-02: Competent
TEST-03: Competent
TEST-04: Competent
TEST-05: Introduced
<!-- STATE:END -->
```

- One line per started stage: `TEST-XX: Level` where Level ∈ {Introduced, Competent, Mastered}
- No line = not started
- Evidence: test files committed and coverage reports

---

## Prerequisite Rule (Testing)

A test stage may require earlier test stages only. It never requires a DSA topic's mastery level. DSA integration points are *opportunities*, not blockers.

---

## Topic Sections (for next_eligible.py cross-check)

Each stage below mirrors the GRAPH block's requires/prefers lines.

### TEST-01: Testing Fundamentals & Assertions

requires:
prefers:

### TEST-02: Test Structure & Organization

requires: TEST-01
prefers:

### TEST-03: Normal, Edge, Boundary, Invalid Inputs

requires: TEST-02
prefers:

### TEST-04: Test-First Development (TDD)

requires: TEST-03
prefers:

### TEST-05: Property-Based Testing with Hypothesis

requires: TEST-03
prefers:

### TEST-06: Property-Based Testing with fast-check

requires: TEST-03
prefers:

### TEST-07: Differential Testing vs Brute-Force

requires: TEST-05
prefers:

### TEST-08: Testing Data Structures & Algorithms

requires: TEST-04
prefers:

### TEST-09: Test Quality & Coverage

requires: TEST-08
prefers:

### TEST-10: Regression Testing

requires: TEST-04
prefers:

### TEST-11: Randomised Testing & Reproducibility

requires: TEST-05 TEST-06
prefers:

### TEST-12: Testing Correctness & Invariants

requires: TEST-07 TEST-08
prefers:

---

## Machine-readable graph (for next_eligible.py)

The following block is the single source of truth for test-stage prerequisites. Cross-checked by `next_eligible.py`.

```text
<!-- GRAPH:BEGIN -->
requires: TEST-01:
requires: TEST-02: TEST-01
requires: TEST-03: TEST-02
requires: TEST-04: TEST-03
requires: TEST-05: TEST-03
requires: TEST-06: TEST-03
requires: TEST-07: TEST-05
requires: TEST-08: TEST-04
requires: TEST-09: TEST-08
requires: TEST-10: TEST-04
requires: TEST-11: TEST-05 TEST-06
requires: TEST-12: TEST-07 TEST-08
<!-- GRAPH:END -->
```

---

## Sources

- pytest docs: **UNVERIFIED reference** (not read in this session)
- Hypothesis docs: **UNVERIFIED reference**
- fast-check docs: **UNVERIFIED reference**
- python-testing-patterns skill: reference only [O]
- Design decisions per Stage A [O]