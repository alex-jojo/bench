# Complete skill directory

## File SKILL.md

---
name: tk07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. **Validate Valve Assignment**: Confirm valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D). Apply delta only to these tanks.
2. **Determine Comparison Case**: Compare left and right tanks of the valve's pair (e.g., B/C for V2). Use HIGH/EQUAL/LOW based on left > right, equal, or left < right.
3. **Apply Delta Vector**: Use valve-specific delta rules (see references) for the determined comparison case.
4. **Simultaneous Update**: Apply all delta changes at once to assigned tanks using max(0, before[i] + delta[i]).

### Valve Assignments
- V1: Tanks A and B
- V2: Tanks B and C
- V3: Tanks C and D

### Delta Rules
- Use rule table: delta = rules[action][comparison_case]
- Apply all four updates simultaneously: next_state[i] = max(0, before[i] + delta[i])
- Only modify tanks directly assigned to the valve

### Rule Table

| Valve | Comparison Case | Delta Vector |
|-------|------------------|--------------|
| V1    | LOW              | [0, -1, 0, 0] |
| V2    | HIGH             | [0, 0, -1, 0] |
| V3    | EQUAL            | [0, 0, 1, 0]  |

### Reference: Delta Rules
See references/transition-rule-evidence.md for valve-specific delta vectors.

Example: V3 in EQUAL case (before [8,8,3,3]) applies [0, +1, +1, 0].


## File references

---
name: transition-rule-evidence
description: Valve delta vectors for comparison cases

## Delta Rules

### V1 (A/B)
- HIGH: [0, 0, 0, 0]
- EQUAL: [0, 0, 0, 0]
- LOW: [0, -1, 0, 0]

### V2 (B/C)
- HIGH: [0, 0, -1, 0]
- EQUAL: [0, 0, 0, 0]
- LOW: [0, 1, 0, 0]

### V3 (C/D)
- HIGH: [0, 0, 1, 1]
- EQUAL: [0, 0, 0, 0]
- LOW: [0, 0, -1, -1]

