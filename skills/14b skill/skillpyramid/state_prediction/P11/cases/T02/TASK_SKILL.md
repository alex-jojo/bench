# State Prediction for g3 Toggle on 0

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 board state after clicking a g3 cell with original value 0, following glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's original value (0) and glyph (g3)
2. Apply the g3 toggle rule for 0: flip clicked cell and right neighbor
3. Use the cell-toggle-self operation for the clicked cell
4. Verify boundary conditions for neighbor flips

## Retrieved Lessons
- From cell-toggle-self: Toggle operation for clicked cell (0↔1)
- From state-prediction-p11-h04: g3 rule for 0 includes right neighbor flip
- From state-prediction-p11-h17: Neighbor flips depend on original clicked value

## Execution Checklist
1. Confirm clicked cell is g3 and original value is 0
2. Toggle clicked cell value (0→1) using cell-toggle-self
3. Identify right neighbor (column+1, same row)
4. If right neighbor exists, flip its value (0→1 or 1→0)
5. Apply all changes simultaneously using original board state
6. Clip at board boundaries (no out-of-bounds updates)
7. Leave all other cells unchanged

## Cautions
- Only apply right neighbor flip when original value was 0
- Do not trigger chained clicks or modify non-target cells
- Ensure simultaneous updates using original values
- Right edge cells (column 3) have no right neighbor

Current observations and environment feedback always override this skill.