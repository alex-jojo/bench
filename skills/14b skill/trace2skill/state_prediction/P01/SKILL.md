# Complete skill directory

## File SKILL.md

---
name: p01-next-state
description: Predict the complete state after one action.
---

## Transition rules

## Transition rules

Apply these glyph-specific rules based on the clicked cell's pre-click value:

- **g1**: Toggle itself if 0; no change if 1 (observed in failures)
- **g2**: Toggle itself if 0; toggle itself and right neighbor (if within bounds) if 1 (unconfirmed; requires testing)
- **g3**: Toggle itself if 0; toggle itself and left neighbor (if within bounds) if 1 (observed in H01: B toggled A and itself)

### Critical Pre-Action Checks
1. Always verify the clicked cell's pre-click value (0/1) before applying rules.
2. Apply changes simultaneously using the original board state.
3. Clip at board boundaries; do not trigger chained clicks.
4. Document unresolved effects (e.g., g2's behavior on 1, g1's behavior on 1) in analysis.

### State-Dependent Planning
- Click only cells that are in the opposite state of the goal (e.g., click 0 to reach 1, or 1 to reach 0).
- Prioritize cells with the greatest discrepancy from the goal state first.

### Efficient Click Order
Resolve mismatches early to minimize revisits. Systematically identify and click cells with value 0 to convert them to 1 when the goal requires flipping specific 0s to 1s without altering cells that must remain 0.

### Key Strategies
1. **Check cell value** before clicking: Only 1s trigger toggles for g3/g2.
2. **Repeated clicks** can re-toggle a cell (e.g., 1 → 0 → 1).
3. **Target regions** by glyph: Use g3 for top-row adjustments, g2 for middle/bottom rows.

- [transition-rules](references/transition-rules.md)


## File references/transition-rules.md

# Transition Rules Examples

**g3 Behavior (Observed):
- Clicking a 1 toggles self and left neighbor (e.g., cell B toggles A and B if 1).
- Clicking a 0 toggles only self.

**g1 Behavior (Observed):
- Clicking a 0 toggles to 1.
- Clicking a 1 has no effect (based on failures).

**g2 Behavior (Unconfirmed):
- Requires testing to determine state-dependent rules.

