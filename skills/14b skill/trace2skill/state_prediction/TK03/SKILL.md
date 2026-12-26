# Complete skill directory

## File SKILL.md

---
name: tk03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


## Validation Checkpoints

- Ensure deltas only modify assigned tanks (e.g., V2 never affects A or D)
- Confirm all four-tank updates are calculated simultaneously
- Clamp negative values to zero after applying deltas
- Refer to [transition-rule-evidence.md](references/transition-rule-evidence.md) for concrete examples of valid delta applications per valve and comparison case


## Valve-Specific Delta Patterns

Each valve has fixed delta vectors based on the comparison case of its connected tanks:

- **V1 (A-B)**
  - HIGH (A > B): [ +1, -1, 0, 0 ]
  - EQUAL: [ 0, 0, 0, 0 ]
  - LOW (A < B): [ -1, +1, 0, 0 ]

- **V2 (B-C)**
  - HIGH (B > C): [ 0, -1, +1, 0 ]
  - EQUAL: [ 0, 0, 0, 0 ]
  - LOW (B < C): [ 0, +1, -1, 0 ]

- **V3 (C-D)**
  - HIGH (C > D): [ 0, 0, -1, +1 ]
  - EQUAL: [ 0, 0, 0, 0 ]
  - LOW (C < D): [ 0, 0, +1, -1 ]

Always verify the comparison case before applying deltas. Apply all four tank updates simultaneously, clamping negative values to 0.


## Valve-Specific Tank Assignments

Before applying any delta vector, explicitly verify which tanks are affected by the valve:
- V1: Only tanks A and B
- V2: Only tanks B and C
- V3: Only tanks C and D

## Critical Application Steps
1. Identify the valve's assigned tanks from the above list
2. Compare the before state to determine the comparison case
3. Retrieve the delta vector from the rule table for [valve][comparison_case]
4. **Apply the delta vector only to the valve's assigned tanks**
5. Set all other tanks' levels to their original values
6. Clamp all updated values to ≥0 simultaneously


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Detailed rule table for valve actions and comparison cases
---

# Transition Rule Evidence

## Valve-Specific Delta Vectors

### V1 (A-B)
| Comparison Case | Delta Vector (A, B, C, D) |
|-----------------|---------------------------|
| HIGH (A > B)    | (+1, -1, 0, 0)            |
| EQUAL (A = B)   | (0, 0, 0, 0)              |
| LOW (A < B)     | (-1, +1, 0, 0)            |

### V2 (B-C)
| Comparison Case | Delta Vector (A, B, C, D) |
|-----------------|---------------------------|
| HIGH (B > C)    | (0, -1, +1, 0)            |
| EQUAL (B = C)   | (0, 0, 0, 0)              |
| LOW (B < C)     | (0, +1, -1, 0)            |

### V3 (C-D)
| Comparison Case | Delta Vector (A, B, C, D) |
|-----------------|---------------------------|
| HIGH (C > D)    | (0, 0, -1, +1)            |
| EQUAL (C = D)   | (0, 0, 0, 0)              |
| LOW (C < D)     | (0, 0, +1, -1)            |

## Validation Examples

### Case 1: V3 EQUAL (C=6, D=6)
- Before: [2, 8, 6, 6]
- Delta: (0, 0, 0, 0)
- After: [2, 8, 6, 6]

### Case 2: V1 LOW (A=0, B=9)
- Before: [0, 9, 5, 6]
- Delta: (-1, +1, 0, 0)
- After: [0, 10, 5, 6]

