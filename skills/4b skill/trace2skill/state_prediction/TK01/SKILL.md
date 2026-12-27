---
name: tk01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
- V1: tanks A & B
- V2: tanks B & C
- V3: tanks C & D

### Delta Application Rules
1. For the specified valve, determine the comparison_case using the assigned tanks:
   - HIGH: left tank > right tank
   - EQUAL: tanks match
   - LOW: left tank < right tank
2. Look up delta vector from rule table: rules[action][comparison_case]
3. Apply delta to all four tanks: next_state[i] = max(0, before[i] + delta[i])
4. Validate HIGH cases have non-zero deltas (e.g., V2 HIGH should not result in [0,0,0,0])
5. Ensure each valve is opened exactly once; repeated openings result in zero delta

### Rule Table

| Valve | Comparison Case | Delta Vector |
|-------|------------------|--------------|
| V1    | HIGH (A>B)       | [ +1, +1, 0, 0 ] |
| V1    | EQUAL (A=B)      | [ 0, 0, 0, 0 ]  |
| V1    | LOW (A<B)        | [ -1, -1, 0, 0 ]|
| V2    | HIGH (B>C)       | [ 0, +1, +1, 0 ]|
| V2    | EQUAL (B=C)      | [ 0, 0, 0, 0 ]  |
| V2    | LOW (B<C)        | [ 0, -1, -1, 0 ]|
| V3    | HIGH (C>D)       | [ 0, 0, +1, +1 ]|
| V3    | EQUAL (C=D)      | [ 0, 0, 0, 0 ]  |
| V3    | LOW (C<D)        | [ 0, 0, -1, -1 ]|

### Special Note
When V3 is activated and tank A increases, verify this is due to a pre-existing rule (not a bug).
