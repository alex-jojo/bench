---
name: tk05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
- V1: Tanks A & B (compare A vs B)
- V2: Tanks B & C (compare B vs C)
- V3: Tanks C & D (compare C vs D)

### Delta Application Rules
- Apply delta only to tanks assigned to the valve (V1: A/B, V2: B/C, V3: C/D)
- Delta is determined by comparison case between assigned tanks:
  - HIGH: left > right
  - EQUAL: left == right
  - LOW: left < right

### Valve-specific Rules

- **V1 (A/B):**
  - HIGH (A>B): [-1, +1, 0, 0]
  - EQUAL (A=B): [0, 0, 0, 0]
  - LOW (A<B): [1, -1, 0, 0]

- **V2 (B/C):**
  - HIGH (B>C): [0, 0, +1, 0]
  - EQUAL (B=C): [0, 0, 0, 0]
  - LOW (B<C): [1, 0, 2, 0]

- **V3 (C/D):**
  - HIGH (C>D): [0, 0, 0, -1]
  - EQUAL (C=D): [0, 0, 0, 0]
  - LOW (C<D): [0, 0, 0, 1]

### Step-by-Step Process
1. Identify the specified valve (V1: A/B, V2: B/C, V3: C/D)
2. Compare the two tanks affected by the valve using:
   - HIGH if left > right
   - EQUAL if left == right
   - LOW if left < right
3. Apply the fixed delta vector for the valve and comparison case (see rule table)
4. Update all four tanks simultaneously: next_state[i] = max(0, before[i] + delta[i])

### Validation Steps
- Always verify delta matches comparison case (e.g., V2/LOW must be [1,0,2,0])
- Clamp all tanks to ≥0 after updates
- Confirm final state aligns with delta vector
