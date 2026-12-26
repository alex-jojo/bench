# Complete skill directory

## File SKILL.md

---
name: tk01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve-Specific Tank Assignments
Each valve affects only specific tanks:
- **V1** modifies tanks A and B
- **V2** modifies tanks B and C
- **V3** modifies tanks C and D

**Critical rule**: Only the tanks explicitly assigned to the opened valve may be modified. All other tanks remain unchanged.

### Negative Level Clamping
After applying changes, any tank level below zero must be set to zero. This applies to all tanks, even if their levels were not modified by the valve operation.

**Implementation requirement**: Clamp all four tanks to `max(0, value)` after applying the delta vector.

### Delta Application Rules
1. Derive delta vectors **exclusively** from the comparison case of the valve's assigned tanks
2. **Only** apply changes to the assigned tank pair (e.g., V1 → A/B, V2 → B/C, V3 → C/D)
3. All updates must be calculated simultaneously using `next_state[i] = max(0, before[i] + delta[i])` to prevent partial state changes

### Valve Delta Rules
Each valve has fixed changes based on comparison cases:

- **V1 (A-B)**
  - HIGH (A > B): [-1, +1, 0, 0] (transfer from A to B)
  - EQUAL: [0, 0, 0, 0] (no change)
  - LOW (A < B): [+1, -1, 0, 0] (transfer from B to A)

- **V2 (B-C)**
  - HIGH (B > C): [0, -1, +1, 0] (transfer from B to C)
  - EQUAL: [0, 0, 0, 0] (no change)
  - LOW (B < C): [0, +1, -1, 0] (transfer from C to B)

- **V3 (C-D)**
  - HIGH (C > D): [0, 0, -1, +1] (transfer from C to D)
  - EQUAL: [0, 0, 0, 0] (no change)
  - LOW (C < D): [0, 0, +1, -1] (transfer from D to C)

### Validation Check
After applying deltas, verify that:
1. The higher tank in the comparison decreases by 1
2. The lower tank increases by 1
3. Zero values are clamped (no negative levels)

### Goal-Aligned Adjustments
Prioritize adjustments that directly address the target state (e.g., lower D if the goal requires it). Avoid steps that create future corrections (e.g., increasing D when it must eventually decrease).

See [references/transition-rule-evidence.md](references/transition-rule-evidence.md) for concrete examples of comparison cases and valid delta vectors for each valve.


## File references/transition-rule-evidence.md

# Transition Rule Evidence
Concrete examples of comparison cases and valid delta vectors for each valve:

## Valve-Specific Change Examples

### V1 (A/B Pair)
**Comparison Cases:**
- HIGH (A > B): Decrease A by 1, increase B by 1 (e.g., [9,8,7,2] → [8,9,7,2])
- EQUAL (A = B): No change (e.g., [8,8,7,2] → [8,8,7,2])
- LOW (A < B): Increase A by 1, decrease B by 1 (e.g., [7,8,7,2] → [8,7,7,2])

### V2 (B/C Pair)
**Comparison Cases:**
- HIGH (B > C): Decrease B by 1, increase C by 1 (e.g., [11,9,10,2] → [11,8,11,2])
- EQUAL (B = C): No change (e.g., [6,7,7,5] → [6,7,7,5])
- LOW (B < C): Increase B by 1, decrease C by 1 (e.g., [6,7,8,5] → [6,8,7,5])

### V3 (C/D Pair)
**Comparison Cases:**
- HIGH (C > D): Decrease C by 1, increase D by 1 (e.g., [6,6,10,3] → [6,6,9,4])
- EQUAL (C = D): No change (e.g., [2,5,4,4] → [2,5,4,4])
- LOW (C < D): Increase C by 1, decrease D by 1 (e.g., [2,5,4,5] → [2,5,5,4])

## Key Constraints
- Changes must only affect the assigned tank pair for each valve
- Consistent change vectors across comparison cases for the same valve
- Zero values must be clamped (no negative levels)

