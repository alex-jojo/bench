# Complete skill directory

## File SKILL.md

---
name: tk06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. **Valve Tank Assignment**: V1 affects A/B, V2 affects B/C, V3 affects C/D. Only these tanks are modified.
2. **Comparison Case**: For valve Vx, compare left (e.g., A for V1) and right (e.g., B for V1) tanks in the before state. Use HIGH if left > right, EQUAL if equal, LOW if left < right.
3. **Delta Application**: Apply the delta vector **only to the valve's assigned tanks**. For example:
   - V1: Apply delta to A and B
   - V2: Apply delta to B and C
   - V3: Apply delta to C and D
   - DO NOT apply deltas to tanks outside the valve's pair.
4. **Delta Vector**: Use rules[action][comparison_case] to get delta for all four tanks. Apply all four updates **simultaneously** using next_state[i] = max(0, before[i] + delta[i]).
5. **Post-Application Check**: Clamp all tank levels to max(0, before + delta) to prevent negative values.

### Valve-specific delta rules

- **V1 (A-B comparison):**
  - LOW (A < B): delta [-1, 0, 0, 0]
  - EQUAL (A = B): delta [0, 0, -1, -1]
  - HIGH (A > B): delta [0, 0, 0, 0]

- **V2 (B-C comparison):**
  - LOW (B < C): delta [0, -1, 0, 0]
  - EQUAL (B = C): delta [0, 0, -1, 0]
  - HIGH (B > C): delta [0, 0, 0, 0]

- **V3 (C-D comparison):**
  - LOW (C < D): delta [0, 0, 0, 1]
  - EQUAL (C = D): delta [1, 0, 0, 0]
  - HIGH (C > D): delta [0, 0, 0, 0]

### Verification checklist
1. Confirm comparison_case using before state
2. Lookup delta vector in valve-specific rules
3. Apply delta to all four tanks simultaneously
4. Clamp negative values to zero
5. Validate against success records for EQUAL cases

### Reference: Valve Tank Mapping
See [Valve Tank Mapping](references/valve-tank-mapping.md) for detailed assignments and edge cases.


## File references/valve-tank-mapping.md

## Valve Tank Mapping
- V1: A/B
- V2: B/C
- V3: C/D

## Comparison Case Logic
For valve Vx, compare left tank (e.g., A for V1) with right tank (e.g., B for V1). Use HIGH if left > right, EQUAL if equal, LOW if left < right.

## Delta Application
Apply all four tank updates simultaneously using the delta vector from the rule table. Never apply changes sequentially.

