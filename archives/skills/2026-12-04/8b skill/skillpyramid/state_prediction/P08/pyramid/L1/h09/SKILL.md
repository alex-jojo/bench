---
name: state-prediction-p08-h09
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with reused toggle operation
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Apply glyph-specific toggle rules using a shared cell-value inversion operation.

## When to Use
- When handling transition rules for glyphs g1, g2, or g3
- As part of state prediction tasks with 3x3 grid interactions

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The cell's current value (0 or 1) before the click
- The cell's position on the 3x3 grid

## Workflow
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the cell's state** (0 or 1) before the click.
3. [reuse skill: toggle-cell-value | when: cell is clicked | provides: value inversion]
4. **If the cell was 0**, apply the following based on glyph:
   - For **g1**, [reuse skill: toggle-cell-value | when: cell below is valid | provides: value inversion]
   - For **g2** or **g3**, [reuse skill: toggle-cell-value | when: cell to the right is valid | provides: value inversion]
5. **Clip at boundaries** (e.g., no neighbor exists beyond the grid).
6. **Simultaneously update all cells** using the original board state.

## Verification
- Confirm the clicked cell's value has flipped
- Ensure neighbor cells are toggled when applicable
- Validate boundary cases where neighbors are out of bounds

## Constraints / Guardrails
- Does not affect cells outside the 3x3 grid
- Clips at board boundaries (no action taken for out-of-bounds cells)
- Does not trigger chained clicks
- Maintains original glyph-specific neighbor rules

## Output
The clicked cell and its designated neighbor (if applicable) have their values inverted (0 ↔ 1)
