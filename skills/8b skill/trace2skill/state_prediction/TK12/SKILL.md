# Complete skill directory

## File SKILL.md

---
name: tk12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignment
V1 affects A and B, V2 affects B and C, V3 affects C and D. Only these tanks are modified when a valve opens.

### Comparison-Based Effects
When a valve opens, compare its connected tanks:
- **HIGH** (left > right): Decrease left tank by 1, increase right tank by 1
- **EQUAL**: No change
- **LOW** (left < right): Increase left tank by 1, decrease right tank by 1

All adjustments occur simultaneously. Clamp values to ≥0. Never modify unassigned tanks.

### Valve Application Steps
1. Compare connected tanks (e.g., V3 checks C vs D)
2. Apply changes based on comparison
3. Validate all four tanks ≥0
4. Track budget usage strictly

### Key Strategies
- Prioritize valves with largest level differences
- Reuse valves for iterative adjustments
- Validate against success_memory patterns (e.g., H05's V3 behavior)

See [Valve Effects](references/valve-effects.md) for detailed behavior and comparison logic.


## File references/valve-effects.md

---
title: Valve Effects
---

## Valve Effects

| Valve | Tanks | Behavior |
|-------|-------|----------|
| V1 | A, B | Adjusts A and B simultaneously |
| V2 | B, C | Adjusts B and C simultaneously |
| V3 | C, D | Adjusts C and D simultaneously |

## Comparison Logic
- **HIGH**: Left tank > Right tank → decrease left, increase right
- **EQUAL**: No change
- **LOW**: Left tank < Right tank → increase left, decrease right

Always verify that valve operations only impact their assigned tanks.

