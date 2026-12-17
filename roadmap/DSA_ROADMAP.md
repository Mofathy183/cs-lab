# DSA Roadmap

18 active topics (DSA-01 through DSA-19, DSA-14 retired). Each topic maps to exactly one primary folder under `python/src/lab/` (snake_case) and `typescript/src/` (kebab-case).

Stable IDs never change or get reused.

---

## DSA-01: Algorithmic Complexity & Big-O

**Primary folder**: `big_o` / `big-o`

requires:
prefers:

**Source**: [S] roadmap.sh DSA: `algorithmic-complexity@VotdHk0_bI3CeoIf-KoKu`, `big-o-notation@oylTfop_JDPHJ3jYuA2Nq`; MIT 6.006 F2011 L1, L23. The following were in the directory listing but not read: `asymptotic-notation@v0LrabYYOKzV4oCXOK2Rs`, `big--notation@CkUi93TvTkEm2_isHNvqr`, `big--notation@Ex6tzu6gwrarWm1CNFufO` — **UNVERIFIED, unexplained**.

**Learning outcomes**:
- Define worst/average/best case; distinguish Big-O, Big-Ω, Big-Θ
- Derive time complexity from loop nests, recursion trees, and recurrence relations
- Derive space complexity (auxiliary + call stack)
- Identify amortized cost (dynamic array, hash table resize)
- Stress-test claims against degenerate inputs (sorted, all-duplicates, empty)

---

## DSA-02: Arrays & Strings

**Primary folder**: `arrays_strings` / `arrays-strings`

requires: DSA-01
prefers:

**Source**: [S] roadmap.sh DSA: `array@lxY3ErxJ_D3zkSAXIBUpv`; MIT 6.006 F2011 L2

**Learning outcomes**:
- Array indexing, slicing, in-place modification
- Two-pointer patterns on arrays
- Prefix/suffix accumulation
- Sliding window (fixed size only; variable-size windows moved to DSA-18)
- String manipulation and encoding basics

---

## DSA-03: Hash Maps & Sets

**Primary folder**: `hash_maps` / `hash-maps`

requires: DSA-01
prefers: DSA-02

**Source**: [S] roadmap.sh DSA: `hash-table` (node ID from directory listing); MIT 6.006 F2011 L8–L10

**Learning outcomes**:
- Hash map vs hash set; collision resolution (chaining, open addressing)
- Load factor, rehashing, amortized O(1)
- Frequency counting, grouping by key
- Complement lookup, two-sum pattern

---

## DSA-04: Linked Lists

**Primary folder**: `linked_lists` / `linked-lists`

requires: DSA-01
prefers: DSA-02

**Source**: [O] roadmap.sh DSA listing includes `linked-list` node

**Learning outcomes**:
- Singly/doubly linked list operations
- Runner technique (fast/slow pointers)
- In-place reversal, merging, cycle detection
- Dummy head / sentinel nodes

---

## DSA-05: Stacks & Queues

**Primary folder**: `stacks_queues` / `stacks-queues`

requires: DSA-01
prefers: DSA-04

**Source**: [O] roadmap.sh DSA listing includes `stack`, `queue` nodes

**Learning outcomes**:
- Stack: LIFO, call stack simulation, monotonic stack
- Queue: FIFO, BFS, circular buffer
- Deque: sliding window max/min
- Implementation with arrays and linked lists

---

## DSA-06: Sorting & Searching (basic)

**Primary folder**: `sorting_searching` / `sorting-searching`

requires: DSA-01, DSA-02, DSA-04
prefers: DSA-03

**Source**: [S] roadmap.sh DSA: `binary-search@Wt74MRKaZcs8lYvfqjffT`, `bubble-sort@zUDKCJCQHLW4c_6A349R3`; MIT 6.006 F2011 L3, L7. `cyclic-sort@L1FIJAluyxG6CGaVLM20O` was in listing — **UNVERIFIED**.

**Learning outcomes**:
- Binary search on sorted arrays (iterative, recursive)
- Basic sorts: insertion, selection, bubble (as anti-patterns)
- Cyclic sort for permutations 1..n
- Search in rotated sorted array
- Built-in sort usage and stability
- Counting sort and radix sort (non-comparison, O(n+k); requires only DSA-01)

---

## DSA-07: Recursion, Backtracking & Divide/Conquer

**Primary folder**: `recursion_backtracking` / `recursion-backtracking`

requires: DSA-01
prefers: DSA-04, DSA-06

**Source**: [S] roadmap.sh DSA: `backtracking@mKoC5o__gLSTjAlq8iXkV`, `divide-and-conquer@xchWhsizaKgYuHPC4Tz9H`; MIT 6.006 F2011 L19–L22. `brute-force@5T2y6Iqi-I_zOtLkeSPzY` was in listing — **UNVERIFIED**.

**Learning outcomes**:
- Recursion: base case, recursive step, call stack
- Backtracking: choose, explore, un-choose; pruning
- Divide and conquer: split, solve, combine
- Subsets, permutations, combinations generation

---

## DSA-08: Trees & BSTs

**Primary folder**: `trees` / `trees`

requires: DSA-04, DSA-06, DSA-07
prefers:

**Source**: [S] roadmap.sh DSA: `binary-trees@RPU5CGp2Li5lk0UB-zNHT`, `binary-search-trees@UYm7unZfXd9Ge5EYV4odb`, `avl-trees@5MCgKpylPzDZaGBEUU51r`; MIT 6.006 F2011 L5–L6. `bb-trees@2G6vn7K11_mPQQ7_IXJ96`, `b-trees@2F6BcbAzICynOK3oEj-Is`, `2-3-trees@o0fNAhJ1LsCdmGzY2ni_x` were in listing — **UNVERIFIED**.

**Learning outcomes**:
- Binary tree traversals (pre/in/post-order, level-order)
- BST property, insert/delete/search, successor/predecessor
- Self-balancing: AVL rotations, red-black intuition
- B-trees, 2-3 trees for disk-based storage

**Reason for DSA-06 require**: Binary search on sorted arrays underpins BST search and tree sort; sorting concepts (in-order traversal = sorted) are foundational.

---

## DSA-09: Heaps & Priority Queues

**Primary folder**: `heaps` / `heaps`

requires: DSA-06, DSA-08
prefers:

**Source**: [S] roadmap.sh DSA: `heap` (node ID from directory listing); MIT 6.006 F2011 L4, S2020 L8

**Learning outcomes**:
- Binary heap: array representation, heapify, push/pop
- Heap sort (in-place, O(n log n))
- Priority queue: Dijkstra, Prim, Huffman
- k-way merge, top-k, median maintenance

**Reason for DSA-08 require**: Heap is a complete binary tree; tree structure and invariants are prerequisites.

---

## DSA-10: Graphs & Graph Algorithms

**Primary folder**: `graphs` / `graphs`

requires: DSA-05, DSA-07, DSA-08
prefers: DSA-09

**Source**: [S] roadmap.sh DSA: `breadth-first-search@c7LdXJPv-5M-NPKSCXYuB`, `depth-first-search@NrPO7vF8Z1WzmA9Ca3Y_E`, `dijkstras-algorithm@87UugvReiywF0E7Acos9U`, `bellman-ford-algoritm@7CgGwdwHnOmISmEPtJegN`; MIT 6.006 F2011 L13–L18. `a-algorithm@AabJqPUwFVBVS02YPDPvL`, `directed-graph@XVw2_dL3uN0SOWmjH1Uao` were in listing — **UNVERIFIED**.

**Learning outcomes**:
- Graph representations: adjacency list, matrix, edge list
- BFS/DFS: connectivity, components, topological sort
- Shortest paths: Dijkstra (non-negative), Bellman-Ford (negative), A*
- MST: Prim (uses heap, DSA-09). Kruskal moved to DSA-15 (uses Union-Find).

---

## DSA-11: Tries

**Primary folder**: `tries` / `tries`

requires: DSA-03, DSA-08
prefers:

**Source**: [O] roadmap.sh DSA listing includes `trie` node

**Learning outcomes**:
- Trie insert/search/startsWith
- Prefix matching, autocomplete
- Memory optimization: compressed trie, ternary search tree
- XOR trie for maximum XOR subarray

---

## DSA-12: Dynamic Programming

**Primary folder**: `dynamic_programming` / `dynamic-programming`

requires: DSA-07
prefers: DSA-08, DSA-10

**Source**: [S] roadmap.sh DSA: `dynamic-programming@jKAZNybU9cxufNBdFsqsP`; MIT 6.006 F2011 L19–L22, S2020 L15–L18

**Learning outcomes**:
- Optimal substructure, overlapping subproblems
- Memoization (top-down) vs tabulation (bottom-up)
- 1D DP (Fibonacci, house robber), 2D DP (edit distance, LCS)
- Interval DP, tree DP, DAG DP
- State compression, bitmask DP

---

## DSA-13: Greedy Algorithms

**Primary folder**: `sorting_searching` / `sorting-searching`

requires: DSA-01, DSA-07
prefers: DSA-06

**Source**: [S] roadmap.sh DSA: `greedy` (node ID from directory listing); [O] stands alone (activity selection, interval scheduling). Huffman coding requires a priority queue (heap) — covered in DSA-09.

**Learning outcomes**:
- Greedy choice property, exchange argument
- Interval scheduling, activity selection (no heap needed)
- Fractional knapsack, gas station, jump game

---

## DSA-15: Union-Find (Disjoint Set)

**Primary folder**: `graphs` / `graphs`

requires: DSA-10
prefers:

**Source**: [S] roadmap.sh DSA: `disjoint-set-union-find@La8XAT0BWvqRCrvQxtZIp` (node ID from listing)

**Learning outcomes**:
- Union by rank, path compression
- Connected components, cycle detection
- Kruskal's MST (uses Union-Find), offline queries
- Rollback Union-Find for persistence

---

## DSA-16: Segment Trees & Fenwick Trees

**Primary folder**: `trees` / `trees`

requires: DSA-08, DSA-06
prefers:

**Source**: [S] roadmap.sh DSA: `segment-tree`, `fenwick-tree` (node IDs from directory listing); [O] structural fit

**Learning outcomes**:
- Fenwick tree: point update, prefix sum (O(log n))
- Segment tree: range query, point/range update, lazy propagation
- Order statistics tree, range minimum/maximum
- Persistent segment tree

---

## DSA-17: Advanced Graph Algorithms

**Primary folder**: `graphs` / `graphs`

requires: DSA-10, DSA-09, DSA-15
prefers:

**Source**: [O] roadmap.sh DSA listing implies advanced topics; needs heaps + union-find

**Learning outcomes**:
- Max flow: Ford-Fulkerson, Edmonds-Karp, Dinic
- Min cut, bipartite matching
- Strongly connected components: Kosaraju, Tarjan
- LCA: binary lifting, Euler tour + RMQ

---

## DSA-18: String Algorithms (KMP, Rabin-Karp)

**Primary folder**: `arrays_strings` / `arrays-strings`

requires: DSA-02, DSA-03
prefers:

**Source**: [S] roadmap.sh DSA: `string-algorithms` (node ID from directory listing); Rabin-Karp uses hashing (DSA-03)

**Learning outcomes**:
- KMP: prefix function, O(n+m) pattern matching
- Rabin-Karp: rolling hash, multiple pattern search
- Z-algorithm, Manacher (palindromes)
- Suffix array, suffix automaton (intro)
- Variable-size sliding window

---

## DSA-19: Efficient Comparison Sorts (Merge/Quick)

**Primary folder**: `sorting_searching` / `sorting-searching`

requires: DSA-01, DSA-02, DSA-04, DSA-07
prefers: DSA-06

**Source**: [O] New topic; divide-and-conquer sorts require recursion

**Learning outcomes**:
- Merge sort: divide, conquer, combine; stability; O(n log n) worst case
- Quick sort: partition, pivot selection, O(n log n) average, O(n²) worst
- Three-way partition (Dutch national flag)
- External sorting, Timsort intro

---

## Retired

- **DSA-14**: Divide & Conquer — merged into DSA-07

---

## Machine-readable graph (for next_eligible.py)

The following block is the single source of truth for prerequisites. The topic sections above use plain `requires:` / `prefers:` lines (no bold) and are cross-checked against this block by `next_eligible.py`.

```text
<!-- GRAPH:BEGIN -->
requires: DSA-01:
requires: DSA-02: DSA-01
requires: DSA-03: DSA-01
requires: DSA-04: DSA-01
requires: DSA-05: DSA-01
requires: DSA-06: DSA-01 DSA-02 DSA-04
requires: DSA-07: DSA-01
requires: DSA-08: DSA-04 DSA-06 DSA-07
requires: DSA-09: DSA-06 DSA-08
requires: DSA-10: DSA-05 DSA-07 DSA-08
requires: DSA-11: DSA-03 DSA-08
requires: DSA-12: DSA-07
requires: DSA-13: DSA-01 DSA-07
requires: DSA-15: DSA-10
requires: DSA-16: DSA-08 DSA-06
requires: DSA-17: DSA-10 DSA-09 DSA-15
requires: DSA-18: DSA-02 DSA-03
requires: DSA-19: DSA-01 DSA-02 DSA-04 DSA-07

prefers: DSA-01:
prefers: DSA-02:
prefers: DSA-03: DSA-02
prefers: DSA-04: DSA-02
prefers: DSA-05: DSA-04
prefers: DSA-06: DSA-03
prefers: DSA-07: DSA-04 DSA-06
prefers: DSA-08:
prefers: DSA-09:
prefers: DSA-10: DSA-09
prefers: DSA-11:
prefers: DSA-12: DSA-08 DSA-10
prefers: DSA-13: DSA-06
prefers: DSA-15:
prefers: DSA-16:
prefers: DSA-17:
prefers: DSA-18:
prefers: DSA-19: DSA-06
<!-- GRAPH:END -->
```