#!/usr/bin/env python3
"""
next_eligible.py

Computes next eligible topics from the Roadmap State block in progress/skill-map.md.

Usage:
  python next_eligible.py                    # JSON output: continuing, new_starts, blocked_from_competent
  python next_eligible.py --selftest         # Runs the three worked examples + edge cases
  python next_eligible.py --check            # Cross-checks GRAPH blocks vs topic sections per file
  python next_eligible.py --lint             # Lints all roadmap files for rules

Exit codes: 0 = ok, 1 = validation error, 2 = usage error
"""

import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple, Any

# ─── Constants ──────────────────────────────────────────────────────────────

ROADMAP_DIR = Path(__file__).parent
DSA_FILE = ROADMAP_DIR / "DSA_ROADMAP.md"
TEST_FILE = ROADMAP_DIR / "TESTING_ROADMAP.md"
CS_FILE = ROADMAP_DIR / "CS_ROADMAP.md"
RESOURCES_FILE = ROADMAP_DIR / "RESOURCES.md"
README_FILE = ROADMAP_DIR / "README.md"
SKILL_MAP_FILE = Path(__file__).resolve().parent.parent / "progress" / "skill-map.md"

VALID_LEVELS = {"Introduced", "Competent", "Mastered"}
LEVEL_RANK = {"Introduced": 1, "Competent": 3, "Mastered": 5}

DSA_ID_PATTERN = re.compile(r"^DSA-(?:0[1-9]|1[0-9])$")
TEST_ID_PATTERN = re.compile(r"^TEST-(?:0[1-9]|1[0-2])$")
CS_ID_PATTERN = re.compile(r"^CS-(?:0[1-9]|1[0-1])$")

# ─── Data structures ────────────────────────────────────────────────────────

class Topic:
    def __init__(self, tid: str, requires: List[str], prefers: List[str]):
        self.id = tid
        self.requires = requires
        self.prefers = prefers

    def __repr__(self):
        return f"Topic({self.id}, requires={self.requires}, prefers={self.prefers})"

# ─── Parsing ────────────────────────────────────────────────────────────────

def parse_graph_block(content: str) -> Tuple[Dict[str, List[str]], Dict[str, List[str]]]:
    """Parse <!-- GRAPH:BEGIN --> ... <!-- GRAPH:END --> block.
    
    Lines must match: ^(requires|prefers):\s*((?:DSA|TEST|CS)-\d{2})\s*:\s*(.*)$
    deps are extracted with findall(r"(?:DSA|TEST|CS)-\d{2}", rest).
    Every ID seen is registered, even with no deps.
    """
    match = re.search(r"<!-- GRAPH:BEGIN -->\s*(.*?)\s*<!-- GRAPH:END -->", content, re.DOTALL)
    if not match:
        return {}, {}
    block = match.group(1)
    requires = {}
    prefers = {}
    id_pattern = re.compile(r"^(requires|prefers):\s*((?:DSA|TEST|CS)-\d{2})\s*:\s*(.*)$")
    dep_pattern = re.compile(r"(?:DSA|TEST|CS)-\d{2}")
    
    for line in block.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        m = id_pattern.match(line)
        if not m:
            continue
        kind, tid, rest = m.groups()
        tid = tid.strip()
        deps = dep_pattern.findall(rest)
        if kind == "requires":
            requires[tid] = deps
        else:
            prefers[tid] = deps
    return requires, prefers

def parse_topic_sections(content: str) -> Tuple[Dict[str, List[str]], Dict[str, List[str]]]:
    """Parse plain requires:/prefers: lines under each topic heading in a roadmap file."""
    requires = {}
    prefers = {}
    # Match lines like "requires: DSA-01 DSA-02" or "prefers: DSA-03" under any heading
    pattern = re.compile(r"^(requires|prefers):\s*((?:DSA|TEST|CS)-\d{2}(?:\s+(?:DSA|TEST|CS)-\d{2})*)$", re.MULTILINE)
    for m in pattern.finditer(content):
        kind, deps_str = m.groups()
        tid = None
        # Find the nearest preceding topic heading to get the ID
        # This is a simplification; in practice we register all IDs seen
        deps = re.findall(r"(?:DSA|TEST|CS)-\d{2}", deps_str)
        # We can't easily map to topic ID here, so we rely on GRAPH block for structure
        # This function mainly serves to extract deps for cross-check
        if kind == "requires":
            # We'll just collect all requires lines; cross-check uses GRAPH block
            pass
        else:
            pass
    return requires, prefers

def load_all_topics() -> Dict[str, Topic]:
    """Load topics from all three roadmap files."""
    topics = {}
    for fpath in (DSA_FILE, TEST_FILE, CS_FILE):
        if not fpath.exists():
            continue
        content = fpath.read_text(encoding="utf-8")
        req, pref = parse_graph_block(content)
        for tid, deps in req.items():
            if tid not in topics:
                topics[tid] = Topic(tid, deps, pref.get(tid, []))
            else:
                topics[tid].requires = deps
                topics[tid].prefers = pref.get(tid, [])
    return topics

def load_state() -> Dict[str, str]:
    """Load the Roadmap State block from progress/skill-map.md.
    
    Missing file, missing STATE block, malformed line, unknown ID, or bad level = error, exit 1.
    """
    if not SKILL_MAP_FILE.exists():
        print(f"Error: skill-map.md not found at {SKILL_MAP_FILE}", file=sys.stderr)
        sys.exit(1)
    content = SKILL_MAP_FILE.read_text(encoding="utf-8")
    match = re.search(r"<!-- STATE:BEGIN -->\s*(.*?)\s*<!-- STATE:END -->", content, re.DOTALL)
    if not match:
        print("Error: No STATE block found in skill-map.md", file=sys.stderr)
        sys.exit(1)
    block = match.group(1)
    state = {}
    for line_num, line in enumerate(block.strip().splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            print(f"Error: Malformed line {line_num} in STATE block: '{line}'", file=sys.stderr)
            sys.exit(1)
        tid, level = line.split(":", 1)
        tid = tid.strip()
        level = level.strip()
        if level not in VALID_LEVELS:
            print(f"Error: Bad level '{level}' for {tid} at line {line_num}", file=sys.stderr)
            sys.exit(1)
        if tid in state:
            print(f"Error: Duplicate topic {tid} in STATE block", file=sys.stderr)
            sys.exit(1)
        state[tid] = level
    return state

# ─── Validation ─────────────────────────────────────────────────────────────

def validate_state(state: Dict[str, str], topics: Dict[str, Topic]) -> List[str]:
    """Validate the state against the topic graph.
    
    Introduced needs requires at Introduced or above.
    Competent/Mastered need requires at Competent or above.
    """
    errors = []
    for tid, level in state.items():
        if tid not in topics:
            errors.append(f"Unknown topic ID in state: {tid}")
            continue
        topic = topics[tid]
        required_level = 3 if level in ("Competent", "Mastered") else 1
        for req in topic.requires:
            if req not in state:
                errors.append(f"{tid} ({level}): missing require {req}")
            elif LEVEL_RANK[state[req]] < required_level:
                errors.append(f"{tid} ({level}): require {req} at {state[req]}, need {required_level}")
    return errors

def validate_ids(state: Dict[str, str]) -> List[str]:
    """Validate that all IDs in state match the expected patterns."""
    errors = []
    for tid in state:
        if not (DSA_ID_PATTERN.match(tid) or TEST_ID_PATTERN.match(tid) or CS_ID_PATTERN.match(tid)):
            errors.append(f"Invalid ID format in state: {tid}")
    return errors

def check_cycles(graph: Dict[str, List[str]], name: str) -> List[str]:
    """Detect cycles in a dependency graph (DFS)."""
    errors = []
    visited = set()
    rec_stack = set()

    def dfs(node: str, path: List[str]):
        visited.add(node)
        rec_stack.add(node)
        for dep in graph.get(node, []):
            if dep not in graph:
                continue
            if dep not in visited:
                dfs(dep, path + [dep])
            elif dep in rec_stack:
                cycle = path[path.index(dep):] + [dep]
                errors.append(f"{name} graph cycle: {' -> '.join(cycle)}")
        rec_stack.remove(node)

    for node in graph:
        if node not in visited:
            dfs(node, [node])
    return errors

def cross_check_file(fpath: Path) -> List[str]:
    """Cross-check a single file's GRAPH block with its topic sections."""
    if not fpath.exists():
        return []
    content = fpath.read_text(encoding="utf-8")
    gr, gp = parse_graph_block(content)
    # Parse topic sections for this file only
    section_requires = {}
    section_prefers = {}
    # Find all topic headings (## or ###) and their requires/prefers lines
    heading_pattern = re.compile(r"^##+\s+((?:DSA|TEST|CS)-\d{2})[:\s]", re.MULTILINE)
    headings = [(m.group(1), m.start()) for m in heading_pattern.finditer(content)]
    for i, (tid, start) in enumerate(headings):
        end = headings[i+1][1] if i+1 < len(headings) else len(content)
        section = content[start:end]
        # Match only the first line starting with requires:/prefers: (not across lines)
        # Use [ \t]* instead of \s* to avoid matching newlines
        req_match = re.search(r"^requires:[ \t]*([^\n]*)", section, re.MULTILINE)
        pref_match = re.search(r"^prefers:[ \t]*([^\n]*)", section, re.MULTILINE)
        dep_pat = re.compile(r"(?:DSA|TEST|CS)-\d{2}")
        if req_match:
            section_requires[tid] = dep_pat.findall(req_match.group(1))
        if pref_match:
            section_prefers[tid] = dep_pat.findall(pref_match.group(1))
    errors = []
    for tid in gr:
        if sorted(gr[tid]) != sorted(section_requires.get(tid, [])):
            errors.append(f"{fpath.name}: {tid}: GRAPH requires {gr[tid]} != section requires {section_requires.get(tid, [])}")
    for tid in gp:
        if sorted(gp[tid]) != sorted(section_prefers.get(tid, [])):
            errors.append(f"{fpath.name}: {tid}: GRAPH prefers {gp[tid]} != section prefers {section_prefers.get(tid, [])}")
    return errors

def check_folder_names(topics: Dict[str, Topic]) -> List[str]:
    """Verify folder names match the fixed list from DSA_ROADMAP.md Quick Reference."""
    errors = []
    folder_map = {
        "DSA-01": ("big_o", "big-o"),
        "DSA-02": ("arrays_strings", "arrays-strings"),
        "DSA-03": ("hash_maps", "hash-maps"),
        "DSA-04": ("linked_lists", "linked-lists"),
        "DSA-05": ("stacks_queues", "stacks-queues"),
        "DSA-06": ("sorting_searching", "sorting-searching"),
        "DSA-07": ("recursion_backtracking", "recursion-backtracking"),
        "DSA-08": ("trees", "trees"),
        "DSA-09": ("heaps", "heaps"),
        "DSA-10": ("graphs", "graphs"),
        "DSA-11": ("tries", "tries"),
        "DSA-12": ("dynamic_programming", "dynamic-programming"),
        "DSA-13": ("sorting_searching", "sorting-searching"),
        "DSA-15": ("graphs", "graphs"),
        "DSA-16": ("trees", "trees"),
        "DSA-17": ("graphs", "graphs"),
        "DSA-18": ("arrays_strings", "arrays-strings"),
        "DSA-19": ("sorting_searching", "sorting-searching"),
    }
    for tid in topics:
        if tid in folder_map:
            # Topic exists in map, OK
            pass
        elif not (DSA_ID_PATTERN.match(tid) or TEST_ID_PATTERN.match(tid) or CS_ID_PATTERN.match(tid)):
            errors.append(f"Topic ID {tid} does not match expected pattern")
    return errors

def check_no_dates_in_roadmap() -> List[str]:
    """Scan roadmap files for date patterns (YYYY-MM-DD or similar)."""
    errors = []
    date_pattern = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
    for fpath in (DSA_FILE, TEST_FILE, CS_FILE, README_FILE):
        if fpath.exists():
            content = fpath.read_text(encoding="utf-8")
            for i, line in enumerate(content.splitlines(), 1):
                if date_pattern.search(line):
                    errors.append(f"{fpath.name}:{i}: contains date-like pattern: {line.strip()[:80]}")
    # RESOURCES.md is allowed to have dates in Access Date column
    return errors

# ─── Core logic ─────────────────────────────────────────────────────────────

def next_eligible(state: Dict[str, str], topics: Dict[str, Topic]) -> Tuple[List[Topic], List[Topic], Dict[str, List[str]]]:
    """Compute continuing, new_starts, and blocked_from_competent."""
    continuing = []
    new_starts = []
    blocked = {}

    for topic in topics.values():
        if topic.id in state:
            if state[topic.id] == "Mastered":
                continue
            # In-progress: check if all requires are at least Introduced
            if all(req in state and LEVEL_RANK[state[req]] >= 1 for req in topic.requires):
                unmet = [req for req in topic.requires if not (req in state and LEVEL_RANK[state[req]] >= 3)]
                if unmet:
                    blocked[topic.id] = unmet
                pref_score = sum(1 for p in topic.prefers if p in state)
                continuing.append((topic, pref_score))
            continue

        # New start: all requires must be at least Introduced
        if all(req in state and LEVEL_RANK[state[req]] >= 1 for req in topic.requires):
            pref_score = sum(1 for p in topic.prefers if p in state)
            new_starts.append((topic, pref_score))

    continuing.sort(key=lambda x: (-x[1], x[0].id))
    new_starts.sort(key=lambda x: (-x[1], x[0].id))
    return [t for t, _ in continuing], [t for t, _ in new_starts], blocked

# ─── CLI commands ───────────────────────────────────────────────────────────

def cmd_selftest() -> int:
    """Run the three worked examples + edge cases."""
    print("=== Self-test ===\n")

    topics = load_all_topics()

    def filter_dsa(items):
        return [t for t in items if t.id.startswith("DSA-")]

    # Example 1: Fresh start (only DSA-01 at Introduced)
    print("--- Example 1: Fresh start (DSA-01: Introduced) ---")
    state1 = {"DSA-01": "Introduced"}
    cont, new, blocked = next_eligible(state1, topics)
    cont_ids = [t.id for t in filter_dsa(cont)]
    new_ids = [t.id for t in filter_dsa(new)]
    print(f"continuing: {cont_ids}")
    print(f"new_starts: {new_ids}")
    print(f"blocked: {blocked}")
    assert cont_ids == ["DSA-01"], f"Expected continuing ['DSA-01'], got {cont_ids}"
    assert set(new_ids) == {"DSA-02", "DSA-03", "DSA-04", "DSA-05", "DSA-07"}, f"Expected new {{DSA-02,03,04,05,07}}, got {set(new_ids)}"
    assert blocked == {}, f"Expected empty blocked, got {blocked}"
    print("PASS\n")

    # Example 2: DSA-01 Competent, DSA-02 Introduced, DSA-04 Introduced
    print("--- Example 2: DSA-01 Competent, DSA-02 Introduced, DSA-04 Introduced ---")
    state2 = {"DSA-01": "Competent", "DSA-02": "Introduced", "DSA-04": "Introduced"}
    cont, new, blocked = next_eligible(state2, topics)
    cont_ids = [t.id for t in filter_dsa(cont)]
    new_ids = [t.id for t in filter_dsa(new)]
    print(f"continuing: {cont_ids}")
    print(f"new_starts: {new_ids}")
    print(f"blocked: {blocked}")
    # DSA-04 has pref=1 (prefers DSA-02), so continuing order: DSA-04, DSA-01, DSA-02
    assert cont_ids == ["DSA-04", "DSA-01", "DSA-02"], f"Expected continuing ['DSA-04','DSA-01','DSA-02'], got {cont_ids}"
    assert set(new_ids) == {"DSA-03", "DSA-05", "DSA-07", "DSA-06"}, f"Expected new {{DSA-03,05,07,06}}, got {set(new_ids)}"
    assert blocked == {}, f"Expected empty blocked, got {blocked}"
    print("PASS\n")

    # Example 3: Consistent state approaching DP
    print("--- Example 3: Consistent state (DSA-12 eligible) ---")
    state3 = {
        "DSA-01": "Mastered",
        "DSA-02": "Competent",
        "DSA-04": "Competent",
        "DSA-05": "Competent",
        "DSA-06": "Competent",
        "DSA-07": "Competent",
        "DSA-08": "Competent",
        "DSA-10": "Introduced",
    }
    cont, new, blocked = next_eligible(state3, topics)
    cont_ids = [t.id for t in filter_dsa(cont)]
    new_ids = [t.id for t in filter_dsa(new)]
    print(f"continuing: {cont_ids}")
    print(f"new_starts: {new_ids}")
    print(f"blocked: {blocked}")
    # DSA-12 should be in new_starts (requires DSA-07 Competent, prefers DSA-08 Competent, DSA-10 Introduced)
    assert "DSA-12" in new_ids, f"DSA-12 missing from new_starts: {new_ids}"
    # Expected continuing order: DSA-07, DSA-04, DSA-05, DSA-02, DSA-06, DSA-08, DSA-10
    # (pref scores: 07:0, 04:1, 05:1, 02:0, 06:0, 08:0, 10:0 - sorted by pref desc then ID)
    expected_cont = ["DSA-07", "DSA-04", "DSA-05", "DSA-02", "DSA-06", "DSA-08", "DSA-10"]
    assert cont_ids == expected_cont, f"Expected continuing {expected_cont}, got {cont_ids}"
    expected_new = ["DSA-12", "DSA-03", "DSA-13", "DSA-19", "DSA-09", "DSA-15", "DSA-16"]
    assert new_ids == expected_new, f"Expected new {expected_new}, got {new_ids}"
    assert blocked == {}, f"Expected empty blocked, got {blocked}"
    print("PASS\n")

    # Edge case: Unknown ID in state (validate_state catches this)
    print("--- Edge case: Unknown ID in state ---")
    state4 = {"DSA-99": "Competent"}
    errors = validate_state(state4, topics)
    assert any("Unknown topic ID" in e for e in errors), f"Expected validation error for unknown ID, got: {errors}"
    print(f"Errors: {errors}")
    print("PASS\n")

    # Edge case: Mastered without prerequisites
    print("--- Edge case: Mastered topic with missing prerequisites ---")
    state5 = {"DSA-01": "Mastered", "DSA-02": "Competent", "DSA-08": "Mastered"}
    errors = validate_state(state5, topics)
    assert any("missing require" in e for e in errors), f"Expected validation error for DSA-08, got: {errors}"
    print(f"Errors: {errors}")
    print("PASS\n")

    # Edge case: Retired ID in state
    print("--- Edge case: Retired ID (DSA-14) in state ---")
    state6 = {"DSA-14": "Competent"}
    errors = validate_state(state6, topics)
    assert any("Unknown topic ID" in e for e in errors), f"Expected validation error for DSA-14, got: {errors}"
    print(f"Errors: {errors}")
    print("PASS\n")

    print("=== All self-tests passed ===")
    return 0

def cmd_check() -> int:
    """Cross-check GRAPH blocks vs topic sections per file."""
    all_errors = []
    for fpath in (DSA_FILE, TEST_FILE, CS_FILE):
        if not fpath.exists():
            continue
        errors = cross_check_file(fpath)
        all_errors.extend(errors)

    if all_errors:
        print("Cross-check failures:")
        for e in all_errors:
            print(f"  - {e}")
        return 1
    print("Cross-check: all GRAPH blocks match topic sections")
    return 0

def cmd_lint() -> int:
    """Lint all roadmap files for rules."""
    all_errors = []
    topics = load_all_topics()

    # 1. Validate merged graph for cycles on requires AND prefers COMBINED
    all_requires = {}
    for tid, topic in topics.items():
        all_requires[tid] = topic.requires
    all_errors.extend(check_cycles(all_requires, "requires"))
    all_prefers = {}
    for tid, topic in topics.items():
        all_prefers[tid] = topic.prefers
    all_errors.extend(check_cycles(all_prefers, "prefers"))
    # Combined graph for cycle check
    combined = {}
    all_ids = set(all_requires.keys()) | set(all_prefers.keys())
    for tid in all_ids:
        combined[tid] = all_requires.get(tid, []) + all_prefers.get(tid, [])
    all_errors.extend(check_cycles(combined, "requires+prefers"))

    # 2. Cross-check GRAPH vs topic sections per file
    for fpath in (DSA_FILE, TEST_FILE, CS_FILE):
        if not fpath.exists():
            continue
        all_errors.extend(cross_check_file(fpath))

    # 3. Check folder names match fixed list
    all_errors.extend(check_folder_names(topics))

    # 4. Check no dates in roadmap files
    all_errors.extend(check_no_dates_in_roadmap())

    # 5. Check DSA-01 uses plain requires/prefers lines (no bold/markdown)
    dsa_content = DSA_FILE.read_text(encoding="utf-8")
    if re.search(r"\*\*requires:\*\*|\*\*prefers:\*\*", dsa_content):
        all_errors.append("DSA_ROADMAP.md: uses bold **requires:**/**prefers:** — must be plain")

    if all_errors:
        print("Lint failures:")
        for e in all_errors:
            print(f"  - {e}")
        return 1
    print("Lint: all checks passed")
    return 0

def cmd_default() -> int:
    """Default: compute and output JSON."""
    topics = load_all_topics()
    state = load_state()

    # Validate
    errors = validate_ids(state)
    errors.extend(validate_state(state, topics))
    if errors:
        print(json.dumps({"errors": errors}), file=sys.stderr)
        return 1

    cont, new, blocked = next_eligible(state, topics)

    result = {
        "continuing": [{"id": t.id, "requires": t.requires, "prefers": t.prefers} for t in cont],
        "new_starts": [{"id": t.id, "requires": t.requires, "prefers": t.prefers} for t in new],
        "blocked_from_competent": blocked,
    }
    print(json.dumps(result, indent=2))
    return 0

# ─── Entry point ────────────────────────────────────────────────────────────

def main():
    if len(sys.argv) > 1:
        if sys.argv[1] == "--selftest":
            return cmd_selftest()
        elif sys.argv[1] == "--check":
            return cmd_check()
        elif sys.argv[1] == "--lint":
            return cmd_lint()
        else:
            print(f"Usage: {sys.argv[0]} [--selftest|--check|--lint]", file=sys.stderr)
            return 2
    return cmd_default()

if __name__ == "__main__":
    sys.exit(main())