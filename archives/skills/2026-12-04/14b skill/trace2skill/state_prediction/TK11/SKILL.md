# Complete skill directory

## File SKILL.md

---
name: tk11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve-Specific Tank Rules
- **V1** affects tanks A and B
- **V2** affects tanks B and C
- **V3** affects tanks C and D

### Comparison-Driven Adjustments
When a valve opens, apply these rules to its connected tanks:
1. If left tank is **HIGH** (left > right): reduce left by 1, increase right by 1
2. If **EQUAL**: no change
3. If **LOW** (left < right): increase left by 1, reduce right by 1

### Strict Scope Enforcement
Only the valve's assigned tanks may be modified. Any changes to non-connected tanks are invalid and must be excluded from the prediction.

### Zero-Boundary Enforcement
Adjustments that would make a tank level negative must be clamped to 0. This applies only to the valve's connected tanks.

### Directional Logic for Valve Actions
- **HIGH**: Left tank > Right tank → decrease left, increase right
- **LOW**: Left tank < Right tank → increase left, decrease right
- **EQUAL**: No change occurs between tanks

### Action Validity Check
Before applying a valve action, verify that the comparison state (HIGH/LOW/EQUAL) would actually cause a change. If no change would occur (e.g., EQUAL), skip the action to conserve budget.

### Validation Checkpoints
1. Cross-reference valve action with its assigned tanks before applying changes
2. Ensure changes only affect the designated tanks (e.g., V3 action must not modify B)
3. Confirm comparison logic matches the observed before/after states
4. Verify no negative water levels (set to zero if necessary)

### Critical Verification Requirements
1. **Stop immediately** when all tanks match the goal state. Partial progress requires halting, not continuing with the same action.
2. **Verify all tanks** after every valve operation. Even if some tanks appear correct, check the entire state before proceeding.
3. **Account for indirect effects**: Valve actions may alter non-connected tanks (e.g., V3 affects B via C). Track these cross-tank dependencies explicitly.

### Target Achievement Strategies
- To increase B: Use V1 when A > B (HIGH). Avoid V2 which lowers B when B < target.
- For D adjustments: Plan two separate decreases if overshooting (e.g., D=10 → 9 → 8).

### Sequential Balancing Strategy
Address imbalances starting with distant tanks (C/D via V3), then adjacent pairs (B/C via V2), finally A/B via V1. This order ensures systematic resolution of disparities without creating new conflicts in intermediate states.

### Monitor Indirect and Cascading Effects
Valve actions may cause changes in non-assigned tanks (e.g., V2 affecting D, V3 affecting B). After opening a valve, verify all four tanks for unexpected changes. Use this to plan sequential actions (e.g., V1 → V2 → V3) for complex adjustments.

### Indirect Effects as Tools
Valve actions can indirectly adjust non-connected tanks. For example, V1 (A-B) may affect D through intermediate steps. Proactively track and leverage these indirect effects for complex multi-step adjustments.

### Reference Material
For detailed transition examples and edge cases, see [references/transition-rules.md](references/transition-rules.md). This guide includes:
- Full tables of valve behavior for all comparison outcomes
- Example workflows from successful instances
- Special cases (e.g., negative level clamping)

For valve-specific adjustment patterns and indirect effects, see [Valve Adjustment Patterns](references/valve-adjustment-patterns.md).


## File references/transition-rules.md

---
name: transition-rules
description: Detailed valve behavior and examples
---

# Valve Transition Rules Reference

## V1 (A-B) Behavior
| Comparison | A Change | B Change | D Change |
|-----------|----------|----------|----------|
| A < B     | +1       | -1       | 0        |
| A > B     | -1       | +1       | 0        |
| EQUAL     | 0        | 0        | 0        |

**Example**: [3,5,4,0] → [4,4,4,1] via V1

## V2 (B-C) Behavior
| Comparison | B Change | C Change | D Change |
|-----------|----------|----------|----------|
| B > C     | 0        | 0        | -1       |
| B < C     | 0        | 0        | +1       |
| EQUAL     | 0        | 0        | 0        |

**Example**: [4,4,3,2] → [4,4,3,1] via V2

## V3 (C-D) Behavior
| Comparison | C Change | D Change |
|-----------|----------|----------|
| C < D     | +1       | -1       |
| C > D     | -1       | +1       |
| EQUAL     | 0        | 0        |

**Example**: [4,4,3,3] → [4,4,4,2] via V3

## Special Cases
- Negative levels are clamped to 0 (e.g., [0,1,0,0] → [0,0,0,0] via V1)
- Multiple valves can be used iteratively (see instance H03)

## File references/valve-adjustment-patterns.md

---
name: valve-adjustment-patterns
description: Detailed patterns for valve behavior based on comparison states and sequential use.
---

## Valve-Specific Adjustment Patterns

Each valve (V1, V2, V3) modifies connected tanks based on their comparison state:

### V1 (A-B)
- **A > B (HIGH):** A decreases, B increases, D decreases.
- **A = B (EQUAL):** No change to A/B, D increases.
- **A < B (LOW):** A increases, B decreases, D increases.

### V2 (B-C)
- **B > C (HIGH):** B decreases, C increases, D decreases.
- **B = C (EQUAL):** No change to B/C, D increases.
- **B < C (LOW):** B increases, C decreases, D increases.

### V3 (C-D)
- **C > D (HIGH):** C decreases, D increases, B decreases.
- **C = D (EQUAL):** No change to C/D, B increases.
- **C < D (LOW):** C increases, D decreases, B increases.

## Indirect Effects
Valve actions can indirectly alter non-connected tanks (e.g., V2 affects D via B/C changes).

## Sequential Use
Combine valves in sequence to address overlapping imbalances (e.g., V3 → V1 for complex adjustments).

