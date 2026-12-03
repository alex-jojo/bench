# Complete skill directory

## File SKILL.md

---
name: p10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Glyph-Specific Transition Rules
- **g1**: Toggles self and adjacent cells if 1; toggles self if 0.
- **g2**: Toggles adjacent cells if 1; toggles self if 0. **Special case**: Toggles diagonally down-left cell (if exists) when 1.
- **g3**: Toggles self and adjacent cells if 0; toggles self if 1.

### Application Rules
1. Read cells in A B C D E F G H I order, left to right and top to bottom.
2. Apply all changes simultaneously using the original board state.
3. Clip boundary cells, keep every other cell unchanged.

### Strategic Click Prioritization
Target **g2** and **g3** cells first, as they influence more cells per click. Prioritize cells with higher adjacency counts for efficient state changes.

### Validation Checklist
- Confirm pre-click state (0/1) for the clicked cell.
- Apply rules based on glyph type and state.
- Ensure boundary cells are clipped and unchanged.


## New Section

## Click Budget Strategies
Use clicks to iteratively adjust cells: prioritize cells with the greatest impact on the goal, and reverse changes by clicking the same cell twice (0 → 1 → 0). Always verify intermediate states against the target to avoid overshooting.

- [transition-rule-evidence](references/transition-rule-evidence.md)

- [transition-rules](references/transition-rules.md)

## File references/transition-rule-evidence.md

# Observed Transitions
- g1 (0) → toggles self
- g1 (1) → toggles self and adjacent cells
- g2 (0) → toggles self
- g2 (1) → toggles adjacent cells and diagonally down-left cell (if exists)
- g3 (0) → toggles self and adjacent cells
- g3 (1) → toggles self

## Validation Checklist
1. Confirm pre-click state (0/1) for the clicked cell.
2. Apply rules based on glyph type and state.
3. Ensure boundary cells are clipped and unchanged.

## File references/transition-rules.md

# Glyph Transition Rules
- **g1**: Toggles self and adjacent cells when clicked on 1; toggles self when clicked on 0.
- **g2**: Toggles adjacent cells when clicked on 1; toggles self when clicked on 0. **Special case**: Toggles diagonally down-left cell (if exists) when 1.
- **g3**: Toggles self and adjacent cells when clicked on 0; toggles self when clicked on 1.

*Note: All changes apply simultaneously using the original board state.*

