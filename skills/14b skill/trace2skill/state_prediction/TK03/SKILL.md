# Complete skill directory

## File SKILL.md

---
name: tk03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

## Incremental Goal Alignment
Apply small, targeted changes through multiple valve operations to gradually approach the goal state. Avoid large disruptions by focusing on stepwise progress. Recognize that valve actions may indirectly affect non-connected tanks (e.g., V2 affecting D). Use these cascading effects for complex adjustments when needed.

## Multi-Valve Coordination Strategy

Prioritize valve sequences that address multiple discrepancies:
1. Use V1 to adjust A/B imbalances
2. Use V2 to adjust B/C imbalances while affecting D
3. Use V3 to balance C/D while affecting A/B
Always verify that combined actions do not create new discrepancies.

## Progress Validation
After applying a valve action, verify that at least one tank's level changed. If no progress was made (e.g., B remains 0 when V1 should transfer to it), skip repeating the same action to preserve budget.

## Deterministic Valve Behavior by Comparison State

- **LOW (left < right):** Left tank increases by 1, right decreases by 1 (e.g., V2 raises B when B < C). 
- **EQUAL (left == right):** No net change (e.g., V2 maintains B and C when EQUAL). 
- **HIGH (left > right):** Left tank decreases by 1, right increases by 1 (e.g., V1 lowers A when A > B).

### Valve-Specific Adjustments
- Use **V1** for A/B adjustments, **V2** for B/C, and **V3** for C/D. Prioritize valves that directly target the tank needing change.

## Reference Material

For detailed examples of valve behavior in all comparison cases, see: [Valve Effect Examples](references/transition-rules-examples.md)

## Validation Constraints

1. **Scope Check**: Only the valve's assigned tanks may be modified.
2. **Direction Check**: Adjustments must align with comparison state (HIGH/LOW/EQUAL).
3. **Zero-Cap Check**: After applying changes, explicitly set any tank level below zero to zero.

## Consistent Modification Rules

Every valve action must alter its assigned tanks by exactly -1, 0, or +1. Even if the net result appears unchanged (e.g., A=5, B=5 → A=5, B=5), the adjustment must be explicitly documented (e.g., V1 EQUAL: A+0, B+0).

## Comparison-Driven Valve Effects

Before applying a valve, determine the comparison state (HIGH, EQUAL, LOW) between its assigned tanks:
1. **HIGH** (left > right): Apply effect that reduces the left tank and increases the right (e.g., V1 HIGH: A-1, B+1)
2. **LOW** (left < right): Apply effect that increases the left and decreases the right (e.g., V2 LOW: B+1, C-1)
3. **EQUAL**: Apply no net change (e.g., V3 EQUAL: C+0, D+0)

**Always cite specific comparison cases in your reasoning**.

## Valve-Specific Tank Assignments

Each valve affects only its assigned tanks:
- **V1**: A and B
- **V2**: B and C
- **V3**: C and D

**Critical Rule**: Changes must only occur to the assigned tanks. For example, V3 actions must never alter A or B.

- [Valve behavior patterns](references/transition-rules.md)


## File references/transition-rules-examples.md

---
name: transition-rules-examples
description: Detailed examples of valve behavior for all comparison cases
---

## Valve Effect Examples

### V1 (A/B) Examples
- **HIGH (A > B)**: A=5, B=3 → A=4, B=4 (A-1, B+1)
- **LOW (A < B)**: A=2, B=5 → A=3, B=4 (A+1, B-1)
- **EQUAL**: A=4, B=4 → A=4, B=4 (no change)

### V2 (B/C) Examples
- **HIGH (B > C)**: B=6, C=2 → B=5, C=3 (B-1, C+1)
- **LOW (B < C)**: B=3, C=7 → B=4, C=6 (B+1, C-1)
- **EQUAL**: B=5, C=5 → B=5, C=5 (no change)

### V3 (C/D) Examples
- **HIGH (C > D)**: C=8, D=3 → C=7, D=4 (C-1, D+1)
- **LOW (C < D)**: C=2, D=9 → C=3, D=8 (C+1, D-1)
- **EQUAL**: C=6, D=6 → C=6, D=6 (no change)

**Note**: All changes must strictly follow these patterns and only affect assigned tanks.

## File references/transition-rules.md

---
name: transition-rules-examples
description: Detailed valve behavior patterns for each comparison state
---

## Valve Behavior Patterns

### V1 (A-B)
| Comparison | A Change | B Change |
|-----------|----------|----------|
| A > B (HIGH) | A-1 | B+1 |
| A = B (EQUAL) | No change | No change |
| A < B (LOW) | A+1 | B-1 |

### V2 (B-C)
| Comparison | B Change | C Change |
|-----------|----------|----------|
| B > C (HIGH) | B-1 | C+1 |
| B = C (EQUAL) | No change | No change |
| B < C (LOW) | B+1 | C-1 |

### V3 (C-D)
| Comparison | C Change | D Change |
|-----------|----------|----------|
| C > D (HIGH) | C-1 | D+1 |
| C = D (EQUAL) | No change | No change |
| C < D (LOW) | C+1 | D-1 |

> Note: These are example patterns. Actual rules must be derived from observed transitions in the task data.

