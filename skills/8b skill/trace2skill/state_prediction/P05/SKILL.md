# Complete skill directory

## File SKILL.md

---
name: p05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Glyph-Specific Transition Rules
- **g1**: Clicking a 0 toggles itself and the cell directly below; clicking a 1 has no effect
- **g2**: Always toggles itself regardless of value
- **g3**: Clicking a 0 toggles only itself; clicking a 1 toggles itself and the cell to its right (clip at boundaries)

### Critical Workflow
1. Verify target cell's pre-click state (0/1) and glyph type
2. Apply glyph-specific rules based on observed state
3. Simultaneously update all affected cells using the original board state
4. Clip at boundaries and avoid chained clicks

### Effective Strategies
1. **Targeted Toggling**: Directly click cells to align with the goal pattern, considering their pre-click state and glyph-specific rules
2. **Iterative Adjustment**: Apply sequential clicks, verifying state changes after each to refine toward the target
3. **State Monitoring**: Track post-click board states to identify deviations and correct them systematically

See [Transition Rule Evidence](references/transition-rule-evidence.md) for detailed interaction patterns.


## Best Practices

1. Verify glyph state (0/1) before clicking
2. Track neighbor interactions explicitly
3. Use systematic order (ABCDEFGHI) for state comparisons
4. Validate boundary conditions for all clicks
5. Prioritize g3 cells (D/E/I) for ripple effects and central cells (C/E/G) for broad influence
6. Apply iterative adjustments with sequential clicks and post-step verification
7. Leverage targeted toggling based on glyph-state-goal alignment

## File references/transition-rule-evidence.md

## Glyph Behavior Examples
- **g1 (value 0)**: Toggles itself and the cell directly below (e.g., A0 → toggles A and B)
- **g1 (value 1)**: No effect
- **g2**: Always toggles itself (e.g., B0 → toggles B)
- **g3 (value 0)**: Toggles only itself (e.g., D0 → toggles D)
- **g3 (value 1)**: Toggles itself and the cell to its right (e.g., E1 → toggles E and F)

*Note: All toggles occur simultaneously using the pre-action state.*

