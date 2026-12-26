# Predict Board State for Instance P10

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g3 (button I) on a 3x3 grid, using glyph-specific transition rules and original board values.

## Possible Strategies
1. Identify the clicked cell's glyph and original value
2. Apply glyph-specific rules for g3:
   - Toggle the clicked cell's value (0 ↔ 1)
   - Flip the left neighbor if original value was 0
3. Use original board values for all calculations
4. Apply changes simultaneously and clip at boundaries

## Retrieved Lessons
- **toggle-clicked-cell-value**: Provides base toggle operation for cell value
- **state-prediction-p10-h08**: Clarifies g3 rules depend on original value:
  - If original value is 0: toggle cell and flip left neighbor
  - If original value is 1: toggle cell only

## Execution Checklist
1. Confirm clicked cell is I (row 3, column 3) with glyph g3
2. Verify original value is 0 (from board state 001110110)
3. Toggle cell I from 0 → 1
4. Flip left neighbor (H, column 2) from 1 → 0
5. Leave all other cells unchanged
6. Apply updates simultaneously using original board values

## Cautions
- Must use original board values for neighbor calculations
- Left neighbor (H) must be clipped if out of bounds (not applicable here)
- No chained clicks or additional effects beyond specified rules
- Only apply changes to clicked cell and left neighbor when original value is 0

Current observations and environment feedback always override this skill.