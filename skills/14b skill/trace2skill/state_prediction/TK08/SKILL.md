# Complete skill directory

## File SKILL.md

---
name: tk08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
Each valve affects specific tanks:
- **V1**: Tanks A and B
- **V2**: Tanks B and C
- **V3**: Tanks C and D

### Comparison Cases
For the assigned tanks of the valve, determine the comparison case:
- **HIGH**: left > right
- **EQUAL**: left == right
- **LOW**: left < right

### Delta Application Rules
1. After identifying the valve's comparison case, retrieve its delta vector from the rule table
2. Validate the delta vector only modifies the valve's assigned tanks
3. Calculate all four tank updates using the original "before" state, not intermediate values
4. Apply changes simultaneously with max(0, before[i] + delta[i])

### Rule Table Reference
See [references/transition-rules.md](references/transition-rules.md) for valve-specific delta vectors by comparison case.

### Validation Checkpoints
1. Verify comparison case using original before state values
2. Cross-reference valve and comparison case in the transition rules table
3. Apply all four deltas simultaneously
4. Clamp negative values to 0 after applying deltas
5. Compare resulting state with recorded after state for validation

### Goal Verification
After each step, verify:
- Only the valve's assigned tanks changed
- Delta vector matches the rule table entry
- Final state exactly matches the target


## File references/transition-rules.md

---
name: transition-rules
description: Valve-specific state change rules for each comparison case
---

# Valve Transition Rules

Each valve (V1, V2, V3) has predefined delta vectors for three comparison cases between its assigned tanks:

## V1 (A vs B)
| Comparison | Delta A | Delta B | Delta C | Delta D |
|----------|---------|---------|---------|---------|
| A > B (HIGH) | -1 | +1 | 0 | 0 |
| A = B (EQUAL) | 0 | 0 | 0 | 0 |
| A < B (LOW) | +1 | -1 | 0 | 0 |

## V2 (B vs C)
| Comparison | Delta A | Delta B | Delta C | Delta D |
|----------|---------|---------|---------|---------|
| B > C (HIGH) | -1 | +1 | -1 | 0 |
| B = C (EQUAL) | 0 | 0 | 0 | 0 |
| B < C (LOW) | +1 | -1 | +1 | 0 |

## V3 (C vs D)
| Comparison | Delta A | Delta B | Delta C | Delta D |
|----------|---------|---------|---------|---------|
| C > D (HIGH) | 0 | 0 | -1 | +1 |
| C = D (EQUAL) | +1 | 0 | 0 | 0 |
| C < D (LOW) | 0 | 0 | +1 | -1 |

**Note**: All changes are applied simultaneously. If a tank's level would drop below zero, set it to zero.

