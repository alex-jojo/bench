---
name: state-prediction-p10-h15
description: |
  Skill for Instance P10 with shared toggle operation
---

# State Prediction for Instance P10

## Purpose
Predict the board state after clicking cells with glyphs g1, g2, or g3, using a reusable toggle operation for base value changes.

## When to Use
When simulating clicks on cells in Instance P10's 3x3 grid, where specific glyphs (g1, g2, g3) have conditional or unconditional toggle rules.

## Inputs / Expected Context
- A board state with cells labeled 0 or 1.
- A clicked cell identified by its position (row, column) and glyph type (g1, g2, g3).
- Original value of the clicked cell before the click.

## Workflow
1. **Identify the clicked cell's glyph and original value** from the board state.
2. **For g1 or g3**:
   - If the original value was **1**, [reuse skill: toggle-clicked-cell-value | when: original value is 1 | provides: toggle cell value].
   - If the original value was **0**, leave the cell unchanged.
3. **For g2**:
   - [reuse skill: toggle-clicked-cell-value | when: any | provides: toggle cell value].
4. **Leave all neighboring cells unchanged**. Apply updates simultaneously using the original board state.

## Verification
- Confirm that only the clicked cell's value has changed (if applicable).
- Ensure no neighboring cells were modified.
- For g1 and g3, verify that toggling occurred **only when the original value was 1**.

## Constraints / Guardrails
- Relies on the `toggle-clicked-cell-value` skill for core value flipping logic.
- Does not handle neighbor interactions; assumes no chained or conditional effects beyond the toggle.
- Only applies to single-cell toggling; does not support glyph-specific neighbor rules.
- g1 and g3 toggles are conditional on the original value being 1.

## Output
- Updated board state with the clicked cell's value flipped (0 ↔ 1) **only when applicable**, and no changes to neighboring cells.
