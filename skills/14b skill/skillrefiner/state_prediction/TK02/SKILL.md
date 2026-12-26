---
name: tk02-next-state
description: Predict the complete state after one action.
---
## Transition rules

### Valve Action Rules

**V1 (A-B):**
- **EQUAL (A=B):** [1,0,0,-1] (A+1, D-1) *supported by H01/H07/H09/H14/H19*
- **HIGH (A>B):** [-1,0,-1,+1] (A-1, C-1, D+1) *supported by H01/H07/H09/H12/H18*
- **LOW (A<B):** [1,0,0,0] (A+1) *supported by H09/H12/H16; conflicting H04 step 2 [-1,0,0,0] unresolved*

**V2 (B-C):**
- **EQUAL (B=C):** [0,0,+1,0] (C+1) *supported by H02/H05/H13; conflicting H13 step 4 [0,0,+1,-1] unresolved*
- **HIGH (B>C):** [-1,0,0,0] (A-1) *supported by H01/H07/H09/H12/H13/H14/H18*
- **LOW (B<C):** [-1,+1,0,+1] (A-1, B+1, D+1) *supported by H01/H03/H06/H08/H12/H13/H17*

**V3 (C-D):**
- **EQUAL (C=D):** [-1,-1,+1,0] (A-1, B-1, C+1) *supported by H01/H04/H17/H19*
- **HIGH (C>D):** [0,0,+1,0] (C+1) *supported by H01/H09/H19; untested in H17*
- **LOW (C<D):** [-1,0,-1,0] (A-1, C-1) *supported by H01/H03/H07/H12/H13/H14/H16/H18*

### Application Rules
1. Identify the specified valve (V1, V2, V3).
2. Compare the assigned tanks:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
3. Use the comparison result (HIGH, EQUAL, LOW) to select the delta vector.
4. Apply the delta vector to all four tanks simultaneously:
   `next_state[i] = max(0, before[i] + delta[i])`

### Key Observations
- V1 LOW has conflicting deltas (H04 step 2 vs H09/H12/H16) → unresolved
- V2 EQUAL has conflicting deltas (H02 step 1 vs H13 step 4) → unresolved
- V3 HIGH is supported but untested in H17
- All negative levels are clamped to zero per rules
