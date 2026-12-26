---
name: tk04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
- V1: A and B
- V2: B and C
- V3: C and D

### Valve Usage Constraints
- Only the specified valve may open once; others must remain inactive.
- Each valve must be opened exactly once. Repeated activations are invalid.

### Comparison Steps
1. For V1, compare A and B; for V2, compare B and C; for V3, compare C and D.
2. Use HIGH (left > right), EQUAL (left = right), or LOW (left < right) based on before-state values.

### Delta Application Rules
- Apply the same delta vector to **all four tanks** (A, B, C, D) simultaneously using `max(0, before[i] + delta[i])`.
- Only the specified valve's assigned tanks influence the delta vector selection.

### State Validation
After applying deltas, verify all four tanks match expected changes. Unexpected modifications (e.g., A changing when V2 is active) indicate incorrect delta vectors.

### Valve Delta Vectors

| Valve | Comparison Case | Delta [A,B,C,D] |
|-------|----------------|------------------|
| V1    | HIGH (A > B)   | [1, 0, -1, 1]    |
| V1    | EQUAL (A = B)  | [0, 0, 0, 0]     |
| V1    | LOW (A < B)    | [0, 0, 0, 0]     |
| V2    | HIGH (B > C)   | [0, 0, 1, -1]    |
| V2    | EQUAL (B = C)  | [0, 0, 0, 0]     |
| V2    | LOW (B < C)    | [0, 0, 0, 1]     |
| V3    | HIGH (C > D)   | [0, -1, 0, 1]    |
| V3    | EQUAL (C = D)  | [0, 0, 0, 0]     |
| V3    | LOW (C < D)    | [0, 0, 0, 0]     |
