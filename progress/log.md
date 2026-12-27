# Problem Log (append only)

## 2026-12-27 | Algorithmic Complexity & Big-O (DSA-01) | Placement diagnostic (no code files) | Python (analysis only) | —

- Link: original diagnostic questions (roadmap outcomes as syllabus)
- Hints needed: 1 overall (occasionally 2+ on verdict questions)
- First approach and why it failed: claimed find_max best case O(1) — loop always runs n times; conflated auxiliary space with output space;
  counted resize copies as NEW size (19) instead of OLD size (15); opened verdict with "yes mostly" on a Θ(n) claim then argued myself into "no"
- Final approach / pattern: trace a small concrete input before concluding; auxiliary = everything except input and output;
  every O/Ω/Θ claim must name its case; amortized = total work across n ops ÷ n (geometric series under doubling)
- Time: n/a (diagnostic demos: Θ(n) linear scan, Θ(n²) triangular nested loop) Space: O(1) aux iterative vs O(n) aux recursive (call stack)
- Edge cases that mattered: empty array, single element (range(0) runs zero times — no guard needed), unsorted at first pair → O(1);
  resize copies old size; +10 constant growth breaks amortized O(1) → O(n) per append
- Confidence (1-5): 3
- Redo on: 2027-01-03
