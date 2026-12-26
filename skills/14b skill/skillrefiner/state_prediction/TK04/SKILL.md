---
name: tk04-next-state
description: Predict the complete state after one action.
---
## Transition rules

### Valve-specific rules

Each valve action applies a fixed delta based on the comparison case (HIGH, LOW, EQUAL) of its assigned tanks:

- **V1 (A vs B)**
  - **HIGH (A > B):** [1, 0, -1, 1] (A+1, B 0, C-1, D+1)
  - **LOW (A < B):** [0, 1, 0, 0] (B+1)
  - **EQUAL (A = B):** Unresolved (no consistent pattern in training data)

- **V2 (B vs C)**
  - **HIGH (B > C):** [1, -1, 1, 0] (A+1, B-1, C+1, D 0)
  - **LOW (B < C):** [0, 0, 0, 1] (D+1)
  - **EQUAL (B = C):** [0, 1, 1, 0] (B+1, C+1)

- **V3 (C vs D)**
  - **HIGH (C > D):** [0, -1, 0, 1] (B-1, D+1) *Note: Conflicts in H09/H20 show unrelated B changes, likely data errors*
  - **LOW (C < D):** [1, 0, 1, -1] (A+1, C+1, D-1)
  - **EQUAL (C = D):** [0, 0, 0, 1] (D+1)

### Application rules

1. Identify the specified valve (V1/V2/V3).
2. Compare the assigned tanks before opening the valve:
   - HIGH if left > right
   - EQUAL if left = right
   - LOW if left < right
3. Apply the corresponding delta vector to all four tanks:
   - next_state[i] = max(0, before[i] + delta[i])

### Key observations
- **H01/H03/H06/H07/H16/H17/H18** confirm V1 HIGH and V3 LOW rules.
- **H12/H13/H14/H19** validate V1 LOW and V2 LOW rules.
- **H04/H12/H17/H18** confirm V2 EQUAL and V3 EQUAL rules.
- **H02/H16/H17** show V2 HIGH and V3 HIGH rules, though H09/H20 suggest potential data errors in V3 HIGH.
- **H05/H02** show conflicting V1 EQUAL cases ([-1,0,1,0] vs no pattern).