# Predict Board After G1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a g1 glyph cell with value 0, applying glyph-specific transition rules while preserving the original board state for all calculations.

## Possible Strategies
1. Confirm the clicked cell is g1 glyph and has value 0
2. Apply base toggle operation to flip the clicked cell's value
3. Execute glyph-specific neighbor update rules based on original clicked value
4. Compute new board state using original values only

## Retrieved Lessons
- Use the base toggle operation to flip the clicked cell's value
- For g1 glyph with original value 0, flip the down neighbor (row+1, same column)
- Apply all changes simultaneously using the original board state
- Respect boundary conditions by skipping out-of-bounds neighbors

## Execution Checklist
- Verify clicked cell is F (row 2, column 3) with glyph g1 and value 0
- Toggle clicked cell value from 0 to 1
- Flip down neighbor (cell I, row 3, column 3) from 0 to 1
- Leave all other cells unchanged
- Apply changes simultaneously using original board state

## Cautions
- Ensure all calculations use the original board state
- Respect boundary conditions by skipping out-of-bounds neighbors
- Only apply neighbor updates for g1 when original value is 0
- Verify that no unintended changes occur to other cells

Current observations and environment feedback always override this skill.