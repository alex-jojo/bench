# Button Click State Prediction for P08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a button with glyph g3, applying glyph-specific transition rules based on the clicked cell's original value.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and original value (0)
2. Apply the g3 transition rule for 0 value: toggle the clicked cell and the cell to the right
3. Calculate the new board state using the original values

## Retrieved Lessons
- **Core Toggle Operation**: Use toggle-cell-value to flip the clicked cell's value (0↔1)
- **Neighbor Interaction**: For g3 with original value 0, toggle the cell to the right
- **Boundary Handling**: Clip changes at board boundaries (no changes for out-of-bounds neighbors)

## Execution Checklist
- Confirm the clicked cell is H (row 3, column 2) with glyph g3
- Verify the clicked cell's original value is 0
- Apply the g3 transition rule for 0 value:
  - Toggle the clicked cell (H) from 0 to 1
  - Toggle the cell to the right (I) from 1 to 0
- Apply all changes simultaneously using the original board state
- Ensure no other cells are modified

## Cautions
- Assumes the g3 transition rule for 0 value requires toggling the cell to the right
- Requires the original board state for accurate calculation
- Respects board boundaries (no changes for out-of-bounds neighbors)

Current observations and environment feedback always override this skill.