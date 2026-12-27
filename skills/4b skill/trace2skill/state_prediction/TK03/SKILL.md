---
name: tk03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


### Valve Assignments
- V1: Tanks A and B
- V2: Tanks B and C
- V3: Tanks C and D

### Delta Application Protocol
1. For the specified valve, determine the comparison case (HIGH/EQUAL/LOW) between its assigned tanks (V1: A/B, V2: B/C, V3: C/D)
2. Retrieve the delta vector from the rule table for this valve and case
3. Apply the delta to all four tanks simultaneously using: next_state[i] = max(0, before[i] + delta[i])
4. Verify consistency across all tanks for this valve's case

⚠️ DO NOT apply deltas to tanks outside the valve's assigned pair
⚠️ DO NOT assume zero changes for HIGH cases

1. Identify the specified valve (V1, V2, or V3)
2. Compare the relevant tanks in the before state:
   - HIGH: left > right
   - EQUAL: left = right
   - LOW: left < right
3. Apply valve-specific delta from rule table:
   - V1 (A=B): [0, 0, 0, 0] (LOW), [0, -1, 0, 0] (HIGH)
   - V2 (B=C): [-1, 0, -1, 0] (EQUAL), [0, 0, 0, 0] (HIGH)
   - V3 (C=D): [-1, 0, -1, 0] (EQUAL), [0, 0, 0, 0] (HIGH)
4. Clamp all tanks to ≥0 after updates

### Delta Rules

- **V1 (A,B):**
  - HIGH (A>B): [1, 0, 0, 0]
  - EQUAL (A=B): [0, 0, 0, 0]
  - LOW (A<B): [-1, 0, 0, 0]

- **V2 (B,C):**
  - HIGH (B>C): [-1, -1, 0, 0]
  - EQUAL (B=C): [0, 0, 0, 0]
  - LOW (B<C): [0, 1, 0, 0]

- **V3 (C,D):**
  - HIGH (C>D): [0, 0, -1, 0]
  - EQUAL (C=D): [0, 0, 0, 0]
  - LOW (C<D): [0, 0, 1, 0]

1. Identify valve: V1 (A/B), V2 (B/C), V3 (C/D)
2. Compare assigned tanks: HIGH (left > right), EQUAL (match), LOW (left < right)
3. Apply valve-specific delta based on comparison case:
   - V1 HIGH: [+1, 0, 0, 0]
   - V1 EQUAL: [0, 0, 0, 0]
   - V1 LOW: [-1, +1, 0, 0]
   - V2 HIGH: [0, +1, -1, 0]
   - V2 EQUAL: [0, 0, -1, 0]
   - V2 LOW: [0, -1, 0, 0]
   - V3 HIGH: [0, 0, 0, +1]
   - V3 EQUAL: [0, 0, -1, 0]
   - V3 LOW: [0, 0, +1, 0]
4. Apply all deltas simultaneously: next_state[i] = max(0, before[i] + delta[i])

### Example Applications

1. V2 in EQUAL case ([8,8,8,7]): delta = [-1, 0, -1, 0] → [7,8,7,7]
2. V3 in EQUAL case ([7,8,7,7]): delta = [-1, 0, -1, 0] → [6,8,6,7]
3. V1 in LOW case ([5,9,7,8]): delta = [0, +1, 0, -1] → [5,10,7,7]
