# Complete skill directory

## File SKILL.md

---
name: tk06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


### Valve Assignments
- **V1**: Tanks A (left) and B (right)
- **V2**: Tanks B (left) and C (right)
- **V3**: Tanks C (left) and D (right)

### Comparison Direction
For all valves, compare the **left tank** value to the **right tank** value:
- HIGH: left > right
- EQUAL: left = right
- LOW: left < right

### Delta Application
1. Identify the specified valve and determine comparison_case from the original before state.
2. Retrieve delta = rules[action][comparison_case].
3. Apply changes only to the valve's assigned tanks:
   - HIGH: decrease left, increase right
   - LOW: increase left, decrease right
   - EQUAL: no change
4. Use next_state[i] = max(0, before[i] + delta[i]) for all four tanks simultaneously.

### Valve Delta Rules
- **V1 (A/B):** 
  - HIGH (A > B): [1, -1, 0, 0]
  - EQUAL (A = B): [0, 0, 0, 0]
  - LOW (A < B): [-1, 1, 0, 0]
- **V2 (B/C):** 
  - HIGH (B > C): [0, 1, -1, 0]
  - EQUAL (B = C): [0, 0, 0, 0]
  - LOW (B < C): [0, -1, 1, 0]
- **V3 (C/D):** 
  - HIGH (C > D): [0, 0, -1, 1]
  - EQUAL (C = D): [0, 0, 0, 0]
  - LOW (C < D): [0, 0, 1, -1]

### Clamping
All final levels are set to max(0, value) after applying deltas.

### Budget Efficiency
Prioritize valves that directly impact goal state discrepancies (e.g., V2 for B/C adjustments). Sequential valve choices should systematically address tank imbalances.

- [Valve delta vectors evidence](references/transition-rule-evidence.md)


## File references/transition-rule-evidence.md

## Valve Delta Vectors

### V2 (B-C)
- **HIGH** (B > C): [0, 1, -1, 0]
- **EQUAL** (B = C): [0, 0, 0, 0]
- **LOW** (B < C): [0, -1, 1, 0]

### V3 (C-D)
- **HIGH** (C > D): [0, 0, -1, 1]
- **EQUAL** (C = D): [0, 0, 0, 0]
- **LOW** (C < D): [0, 0, 1, -1]

