---
name: tk02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Connections and Comparison
- **V1** affects A and B; compare A vs B
- **V2** affects B and C; compare B vs C
- **V3** affects C and D; compare C vs D

### Delta Application
1. Fetch delta vector from `rules[action][comparison_case]` (applies to all four tanks [A, B, C, D])
2. Apply changes simultaneously: `next_state[i] = max(0, before[i] + delta[i])`
3. Clamp all values to ≥0 post-application

### Workflow Steps
1. **Determine Comparison Case**: Use pre-action state of connected tanks (e.g., V1: A vs B)
2. **Apply Delta Vector**: Use same delta for all four tanks
3. **Iterative Adjustments**: Re-evaluate comparison cases after each action for sequential corrections (e.g., V2 → V3 → V2 → V1 → V3)

### Best Practices
- **Prioritize Middle Tanks**: Use V2 (B/C) first to stabilize levels
- **Valve Reuse**: Reuse valves to shift comparison cases (e.g., EQUAL → HIGH) and trigger distinct deltas
- **Indirect Effects**: Monitor non-connected tanks impacted by full delta vectors

### Strategic Prioritization
- Address tanks with largest discrepancies from target values first
- Use valve sequences (e.g., V2 → V3 → V1) for systematic imbalances
- Reserve budget for final corrections (e.g., V1 to incrementally adjust A from 5→6)

### Critical Checks
- Validate delta consistency across all tanks
- Ensure simultaneous updates, not incremental
- Clamp levels to ≥0
- Balance LOW comparisons by increasing lower tanks and decreasing higher ones
