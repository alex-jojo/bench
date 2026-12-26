# Complete skill directory

## File SKILL.md

---
name: tk06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve-Tank Assignments
- **V1** affects tanks A and B
- **V2** affects tanks B and C
- **V3** affects tanks C and D

### Delta Application Rules
1. Only modify tanks assigned to the active valve (e.g., V2 only affects B and C)
2. Use a predefined rule table to map (valve, comparison_case) to exact delta vectors for all four tanks
3. Apply all four-tank changes simultaneously using `next_state[i] = max(0, before[i] + delta[i])`
4. Clamp negative results to zero
5. Ensure non-zero deltas for active valves unless constrained by zero-boundaries

### Validation Checkpoints
- Before applying deltas, verify the opened valve's connected tanks match the delta vector's non-zero entries
- Confirm all tank updates are applied simultaneously, not sequentially
- Ensure no tank outside the valve's scope receives a non-zero delta
- Cross-reference comparison case and valve assignment to prevent misaligned delta vectors

### Comparison Case Rules
- Compare **only** the assigned tanks for each valve:
  - V1: A vs. B
  - V2: B vs. C
  - V3: C vs. D
- The delta vector depends on this comparison and must only affect the assigned tanks

### Goal-Aligned Valve Selection
Prioritize valves that directly address unmet goal requirements. For example:
- If A is below target, use V1 (affects A/B)
- If D needs adjustment, use V3 (affects C/D)
- Avoid counterproductive actions like lowering A below its goal value

### Valve-Specific Transition Rules

Apply these exact change vectors based on valve and comparison case (validated by success records H02-H05):

| Valve | Comparison Case | A | B | C | D | Example |
|-------|------------------|---|---|---|---|---------|
| V1    | A/B LOW (A < B)  | -1| 0 | 0 | 0 | [3,4,7,7] → [2,4,7,7] |
| V1    | A/B EQUAL        | 0 | 0 | 0 | 0 | [5,5,2,1] → [5,5,2,1] |
| V1    | A/B HIGH (A > B) | +1| 0 | -1| +1 | [11,5,3,1] → [12,5,2,2] |
| V2    | B/C LOW (B < C)  | +1| 0 | -1| -1 | [2,4,7,7] → [3,4,6,6] |
| V2    | B/C EQUAL        | +1| 0 | 0 | 0 | [10,3,3,2] → [11,3,3,2] |
| V2    | B/C HIGH (B > C) | 0 | 0 | +1| -1 | [12,12,7,10] → [12,12,8,9] |
| V3    | C/D LOW (C < D)  | 0 | +1| +1| -1 | [11,3,3,2] → [11,4,4,1] |
| V3    | C/D EQUAL        | +1| 0 | 0 | 0 | [3,4,6,6] → [4,4,6,6] |
| V3    | C/D HIGH (C > D) | 0 | +1| -1| +1 | [11,3,3,2] → [11,4,2,3] |

*Apply all changes simultaneously. Clamp negative values to 0. Examples reflect exact delta vectors observed in success records.*

See [references/transition-rule-evidence.md](references/transition-rule-evidence.md) for detailed rule tables showing delta vectors for each valve/comparison case combination.


## File references/transition-rule-evidence.md

# Transition Rule Evidence
This file contains predefined delta vectors for each (valve, comparison_case) combination. Example:

## V1 (A/B)
- HIGH: [1, -1, 0, 0]
- EQUAL: [0, 0, 0, 0]
- LOW: [-1, 1, 0, 0]

