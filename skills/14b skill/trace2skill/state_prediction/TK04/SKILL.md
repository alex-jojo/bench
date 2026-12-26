# Complete skill directory

## File SKILL.md

---
name: tk04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve-Specific Tank Assignments

Before applying any delta vector, verify the valve's assigned tanks:
- **V1**: Tanks A and B
- **V2**: Tanks B and C
- **V3**: Tanks C and D

Only the assigned tanks may change during valve operation. All other tanks must remain unchanged (delta = 0).

### Delta Application Workflow
1. Identify the specified valve.
2. Determine the comparison case (HIGH, EQUAL, LOW) **only for the valve's assigned tanks** (e.g., V2 compares B and C).
3. Retrieve the delta vector from the rule table for the valve and case.
4. Apply the delta **only to the assigned tanks**, with unconnected tanks retaining their values.
5. Calculate all tank updates simultaneously using `next_state[i] = max(0, before[i] + delta[i])`.
6. Validate that only the valve's assigned tanks were modified.

### Critical Validation Steps
1. **Valve-Tank Alignment Check**: Confirm deltas only affect assigned tanks (e.g., V2 must not alter A or D).
2. **Comparison Case Verification**: Cross-check the determined comparison case against the valve's assigned tanks (e.g., V3 always compares C and D).
3. **Full-State Post-Action Audit**: After applying deltas, explicitly check all four tanks against the goal state. If any tank exceeds its target, plan corrective actions in subsequent steps.

Consult the reference file `references/transition-rules.md` for valve-specific delta vectors based on comparison cases (HIGH, EQUAL, LOW). Apply changes simultaneously and clamp negative values to zero. Always validate that all tank levels remain non-negative after applying deltas.

- [transition-rules](references/transition-rules.md)


## File references/transition-rules.md

---
name: transition-rules
description: Valve-specific state changes by comparison case
---

# Valve Transition Rules

## V1 (A-B)
| Comparison | Delta A | Delta B | Delta C | Delta D |
|------------|---------|---------|---------|---------|
| HIGH (A > B) | 0 | -1 | 0 | 0 |
| EQUAL (A = B) | 0 | 0 | 0 | 0 |
| LOW (A < B) | 0 | +1 | 0 | 0 |

## V2 (B-C)
| Comparison | Delta A | Delta B | Delta C | Delta D |
|------------|---------|---------|---------|---------|
| HIGH (B > C) | 0 | -1 | +1 | 0 |
| EQUAL (B = C) | 0 | 0 | 0 | 0 |
| LOW (B < C) | 0 | +1 | -1 | 0 |

## V3 (C-D)
| Comparison | Delta A | Delta B | Delta C | Delta D |
|------------|---------|---------|---------|---------|
| HIGH (C > D) | 0 | 0 | 0 | +1 |
| EQUAL (C = D) | 0 | 0 | 0 | 0 |
| LOW (C < D) | 0 | 0 | -1 | +1 |

