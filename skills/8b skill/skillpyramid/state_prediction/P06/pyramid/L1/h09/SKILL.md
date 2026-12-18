---
name: state-prediction-p06-h09
description: |
  Skill for P06: Board Transition Rules using reusable cell flipping logic
---

# Skill for P06: Board Transition Rules

## Purpose
Apply board transition rules by reusing a standardized cell flipping operation with glyph and value-based neighbor interactions.

## When to Use
- When applying transition rules to the P06 3x3 board instance.
- When a cell with glyph g1, g2, or g3 is clicked and its value is known.

## Inputs / Expected Context
- The glyph of the clicked cell (g1, g2, g3).
- The cell's value (0 or 1) before the click.
- The original board state for simultaneous updates.
- Neighbor positions relative to the clicked cell.

## Workflow
1. **Identify Glyph**: Determine the glyph (g1, g2, g3) of the clicked cell.
2. **Check Value**: Note the cell's value (0 or 1) before the click.
3. **Invoke Reusable Logic**:
   [reuse skill: cell-flipping-with-glyph-value-neighbor-interaction | when: glyph identified | provides: value-dependent flipping and neighbor interaction]
4. **Output Result**: Return the updated board state from the reusable skill's output.

## Verification
- Confirm the clicked cell's value is toggled (0 ↔ 1).
- Validate neighbor interactions match glyph-specific rules.
- Ensure boundary conditions are handled correctly via the reusable skill.

## Constraints / Guardrails
- Requires the original board state for simultaneous updates.
- Depends on the reusable skill for glyph-value interaction logic.
- Does not handle unresolved cases (e.g., g3 when clicked as 0).

## Output
- The updated board state with the clicked cell and its neighbors modified according to glyph and value rules.
