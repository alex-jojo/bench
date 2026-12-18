# Predict Board State for P01 Instance

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g3 cell with value 1 in a 3x3 grid using transition rules that toggle the clicked cell and its left neighbor.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and value (1) from the original board state
2. Apply the base toggle operation to the clicked cell (B) using toggle-clicked-cell
3. Toggle the left neighbor (A) since the original value was 1
4. Apply all changes simultaneously using the original board state

## Retrieved Lessons
- **toggle-clicked-cell**: Base operation for flipping cell values (0↔1)
- **g3 transition rule**: When g3 is clicked with value 1, toggle the cell and its left neighbor
- **Boundary handling**: Left neighbor for column 1 cells is clipped (no change)

## Execution Checklist
- Verify the clicked cell is B (row 1, column 2) with glyph g3
- Confirm the original value of B is 1 (from board state 010010111)
- Apply base toggle to B: 1 → 0
- Toggle left neighbor A: 0 → 1 (since original value was 1)
- Keep all other cells unchanged (C, D, E, F, G, H, I remain same)
- Ensure all updates use the original board state (010010111)

## Cautions
- Same glyph may have different effects based on clicked cell value
- Updates must use original board state, not intermediate changes
- Neighbor interactions depend on both clicked and neighbor values
- Left neighbor for column 1 cells (A) has no additional effect

Current observations and environment feedback always override this skill.