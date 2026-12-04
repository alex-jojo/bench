# Complete skill directory

## File SKILL.md

---
name: p05-next-state
description: Predict the complete state after one action.
---

## Transition rules

See [references/glyph-rules.md](references/glyph-rules.md) for detailed examples of glyph interactions and edge cases.

## Transition rules

Infer how the requested action changes the pre-action state by applying these glyph-specific rules:

### Glyph-Specific Transition Rules

- **g1**: Clicking toggles the clicked cell and:
  - The cell directly below if the clicked cell was **1** (observed in step 5: F→I)
  - The cell to the right if the clicked cell was **0** (observed in step 6: B→E)

- **g2**: Clicking toggles only the clicked cell (0 ⇄ 1), regardless of its pre-click value. No adjacent effects observed.

- **g3**: Clicking toggles the clicked cell and the cell to its right (if within bounds). Applies to both 0 and 1 values. Example: Clicking D (g3) on 1 flips D and E.

### Key Constraints

- Effects depend only on the glyph and pre-click state (0/1), not the goal or remaining clicks.
- All changes occur simultaneously using the original board state before the click.
- Boundary clipping applies: actions at edges affect only available cells (e.g., rightmost column has no right neighbor).

### Action Execution Checklist
1. Verify the clicked cell's pre-action state (0/1)
2. Apply the glyph's rule for that state, clipping at boundaries
3. Compare the resulting state with the goal state for the target cell
4. Skip actions that would conflict with the goal unless no alternative exists

### Goal Alignment Priority
- Always prioritize clicking cells that directly contribute to the goal state (e.g., if goal requires G=1, ensure G is targeted even if other cells seem urgent).


## File references/glyph-rules.md

# Glyph-Specific Transition Rules

**g1 (1):** Clicking F (row 2, column 3) toggles I (row 3, column 3)
**g1 (0):** Clicking B (row 1, column 2) toggles E (row 2, column 2)
**g2:** Clicking G (row 3, column 1) toggles only G (no neighbors)
**g3 (1):** Clicking E (row 2, column 2) toggles F (row 2, column 3)
**g3 (0):** Clicking I (row 3, column 3) toggles only I (no right neighbor)
**Unresolved:** g1's diagonal toggling (e.g., clicking B on 0 toggles E) may conflict with other observed patterns.

