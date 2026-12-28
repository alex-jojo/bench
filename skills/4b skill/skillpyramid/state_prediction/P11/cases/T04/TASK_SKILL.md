# Predict Glyph g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g3 cell with value 1, applying transition rules to the clicked cell and its neighbors.

## Possible Strategies
1. Identify the clicked cell (button A) and confirm its glyph is g3.
2. Verify the clicked cell's value is 1.
3. Apply the transition rules for glyph g3: flip the clicked cell's value and update neighbors based on the stencil and neighbor_table.

## Retrieved Lessons
- **base-cell-flip**: Flips the clicked cell's value between 0 and 1 without affecting neighbors.
- **state-prediction-p11-h16**: For glyph g3, no neighbor changes are applied when the cell is clicked.

## Execution Checklist
1. **Locate button A**: Confirm it is at row 1, column 1 with glyph g3.
2. **Check clicked cell value**: Confirm it is 1.
3. **Apply g3 transition rules**:
   - Flip the clicked cell (A) from 1 to 0.
   - No neighbors are modified (per state-prediction-p11-h16).

## Cautions
- Ensure the stencil (neighbors) is correctly identified for glyph g3.
- Neighbor_table depends on glyph and clicked value, but for g3, no neighbors are changed.
- Current observations and environment feedback always override this skill.