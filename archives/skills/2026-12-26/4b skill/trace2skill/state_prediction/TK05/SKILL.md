---
name: tk05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignment Rules
Valve V1 affects tanks A and B
Valve V2 affects tanks B and C
Valve V3 affects tanks C and D

### Delta Application
1. For valve action, determine comparison_case of its assigned tanks
2. Apply delta vector only to the valve's assigned tanks
3. Never modify unassigned tanks
4. Use the same delta vector for all four tanks [A,B,C,D] in order

### Delta Rules

- **V1 (A-B):**
  - HIGH: [+1, +1, 0, 0]
  - EQUAL: [0, 0, 0, 0]
  - LOW: [-1, -1, 0, 0]

- **V2 (B-C):**
  - HIGH: [0, +1, +1, 0]
  - EQUAL: [0, 0, 0, 0]
  - LOW: [0, +1, +1, 0]

- **V3 (C-D):**
  - HIGH: [0, 0, 0, -1]
  - EQUAL: [0, 0, 0, 0]
  - LOW: [0, 0, 0, 0]

Apply the delta vector to all four tanks simultaneously. If a resulting level is below zero, set it to zero.

1. **Valve Assignment Check**: For valve *V1*, only tanks A and B are modified; for *V2*, only B and C; for *V3*, only C and D. Never modify other tanks.
2. **Comparison Case Verification**: Before applying delta, explicitly compare the left and right tanks in the valve's assignment (e.g., for V3: compare C and D) to determine the comparison_case.
3. **Simultaneous Delta Application**: Apply all four tank updates at once using the delta vector. Never modify tanks sequentially.

Verify delta vectors match valve's assigned tanks and apply to all four tanks. For V3, ensure deltas only affect C/D, not B. Align valve selection with goal state [2,6,14,6].
