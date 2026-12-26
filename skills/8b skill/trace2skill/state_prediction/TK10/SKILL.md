# Complete skill directory

## File SKILL.md

---
name: tk10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
- **V1**: Tanks A and B
- **V2**: Tanks B and C
- **V3**: Tanks C and D

### Comparison Logic
1. For V1 (A-B), compare A and B
2. For V2 (B-C), compare B and C
3. For V3 (C-D), compare C and D

### Delta Rules
- **V1 (A/B)**:
  - HIGH (A > B): [1, -1, 0, 0]
  - EQUAL (A = B): [0, 0, 0, 0]
  - LOW (A < B): [-1, 1, 0, 0]
- **V2 (B/C)**:
  - HIGH (B > C): [0, 1, -1, 0]
  - EQUAL (B = C): [0, 0, 0, 0]
  - LOW (B < C): [0, -1, 1, 0]
- **V3 (C/D)**:
  - HIGH (C > D): [0, 0, 1, -1]
  - EQUAL (C = D): [0, 0, 0, 0]
  - LOW (C < D): [0, 0, -1, 1]

### Delta Application
Apply delta = rules[action][comparison_case] to all four tanks simultaneously. Clamp results to ≥0. Always verify comparison case before applying deltas.

### Evidence
See [references/transition-rule-evidence.md](references/transition-rule-evidence.md) for verified examples.


## File references/transition-rule-evidence.md

## Transition Rule Evidence

### V2 in HIGH (B > C)
Before: [8, 10, 6, 9] → After: [8, 11, 5, 9] (Δ: [0,1,-1,0])

### V1 in LOW (A < B)
Before: [9, 10, 6, 8] → After: [8, 10, 6, 8] (Δ: [-1,1,0,0])

### V3 in LOW (C < D)
Before: [8, 10, 6, 10] → After: [8, 10, 5, 10] (Δ: [0,0,-1,0])

