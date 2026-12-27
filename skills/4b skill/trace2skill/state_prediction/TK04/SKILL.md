---
name: tk04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve-Tank Mapping
- V1: Tanks A & B
- V2: Tanks B & C
- V3: Tanks C & D

### Delta Scope Check
Only tanks assigned to the opened valve may be modified. Other tanks remain unchanged.

### Delta Application Rules
1. For the specified valve, determine the comparison case (HIGH, EQUAL, LOW) between its assigned tanks using the before-state values.
2. Apply the fixed delta vector for the valve and comparison case to all four tanks [A, B, C, D] simultaneously using the before-state values.
3. Ensure valve V1 affects A/B, V2 affects B/C, and V3 affects C/D as per valve assignments.

### Delta Rules
For each valve and comparison case, apply the following delta vector (changes to [A,B,C,D]):

- **V1 (A/B):**
  - HIGH: [0, -1, 0, 0]
  - EQUAL: [0, 0, 0, 0]
  - LOW: [0, +1, 0, 0]

- **V2 (B/C):**
  - HIGH: [0, 1, -1, 0]
  - EQUAL: [0, 0, 0, 0]
  - LOW: [0, 0, 0, 1]

- **V3 (C/D):**
  - HIGH: [0, -1, 0, 1]
  - EQUAL: [0, 0, 0, 0]
  - LOW: [0, 0, 0, -1]

### Comparison Case Definitions
- HIGH: Left tank > Right tank
- EQUAL: Left tank = Right tank
- LOW: Left tank < Right tank

### Verification
After applying delta, check all tanks are ≥ 0. If any tank would be < 0, set to 0.

1. For valve action, determine comparison_case between its assigned tanks:
   - V1 (A/B): HIGH if A>B, EQUAL if A=B, LOW if A<B
   - V2 (B/C): HIGH if B>C, EQUAL if B=C, LOW if B<C
   - V3 (C/D): HIGH if C>D, EQUAL if C=D, LOW if C<D
2. Apply predefined delta vectors based on action and comparison_case:
   - V1 HIGH: [0, -1, 0, 0]
   - V1 LOW: [0, +1, 0, 0]
   - V2 HIGH: [0, 1, -1, 0]
   - V2 LOW: [0, 0, 0, 1]
   - V3 HIGH: [0, -1, 0, 1]
   - V3 LOW: [0, 0, 0, -1]
3. Apply all deltas simultaneously: next_state[i] = max(0, before[i] + delta[i])
