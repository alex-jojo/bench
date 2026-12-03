# Complete skill directory

## File SKILL.md

---
name: p09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Glyph-specific transition rules
- **g1**: Toggles self, right, and down cells (state 1); toggles self only (state 0)
- **g2**: Toggles self, left, and right cells (state 1); toggles self only (state 0)
- **g3**: Toggles self only (state 1); toggles self and adjacent cells (state 0)

### Critical workflow
1. Read original state order (ABCDEFGHI)
2. Check cell value (0/1) before clicking
3. Apply all changes simultaneously using original state
4. Clip boundary interactions

### Strategic guidance
- Prioritize g1/g2 in state 1 for maximum impact
- Use sequential toggling: start with boundary cells (A, I, D, G) then progress inward
- Reserve 0-value clicks for precise adjustments
- Edge cells toggle fewer neighbors than internal cells


## References

### [transition-rule-evidence.md](references/transition-rule-evidence.md)
Contains detailed analysis of glyph toggle behaviors and optimal clicking strategies from successful runs.

## Strategy Tips

Use systematic toggling: target cells in sequences that incrementally align with the goal. Always compare pre-click and post-click states for all affected cells. Verify boundary constraints and glyph-specific rules before applying transitions.

## File references/transition-rule-evidence.md

## Glyph Toggle Rules

| Glyph | State | Toggles |
|-------|-------|--------|
| g1 | 1 | Self, right, down |
| g1 | 0 | Self only |
| g2 | 1 | Self, left, right |
| g2 | 0 | Self only |
| g3 | 1 | Self only |
| g3 | 0 | Self and adjacent |

## Strategic Guidance

- Click g1/g2 in state 1 first to maximize cell changes
- 0-value clicks only affect self; use sparingly for precise adjustments
- Edge cells (A, I, D, G) toggle fewer neighbors than internal cells (B, C, E, F, H)

