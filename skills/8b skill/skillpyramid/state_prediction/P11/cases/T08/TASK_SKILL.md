# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after applying glyph-specific transition rules to the clicked cell and its neighbors, using the original board state for simultaneous updates.

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and original value (1)
2. Apply g1's transition rules: toggle the clicked cell and its up neighbor (if exists)
3. Use the original board state for all calculations
4. Construct the resulting board state after simultaneous updates

## Retrieved Lessons
- For g1, clicking a cell with value 1 toggles the clicked cell and its up neighbor (if exists)
- All updates must use the original board state
- Neighbors outside the board boundaries are clipped and ignored

## Execution Checklist
- Confirm the clicked cell's glyph is g1
- Verify the clicked cell's original value is 1
- Apply the toggle to the clicked cell (B)
- Check for up neighbor (row 0, column 2) - does not exist
- Leave all other cells unchanged
- Construct the new board state using the original values

## Cautions
- Ensure all updates use the original board state
- Respect boundary conditions by ignoring out-of-bounds neighbors
- Verify that only the clicked cell is modified when no valid neighbors exist

Current observations and environment feedback always override this skill.