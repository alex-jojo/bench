# Predict Board After Clicking Glyph g3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g3 cell, applying the transition rules for the clicked cell and its neighbors.

## Possible Strategies
1. Identify the clicked cell (I) and confirm its glyph (g3).
2. Verify the clicked cell's pre-click value (1).
3. Apply the g3 transition rules for a clicked cell value of 1.
4. Determine affected neighbors (F and H).
5. Use neighbor_table to update neighbors based on (clicked, neighbor) pairs.
6. Flip the clicked cell's value.
7. Combine all updates into the new board state.

## Retrieved Lessons
- **Glyph g3**: When clicked, the cell flips (0→1 or 1→0). No neighbors are affected (self stencil).
- **Neighbor Table**: For g3, no neighbors are affected, so no changes to adjacent cells.
- **Boundary Behavior**: Neighbors outside the board are not affected.

## Execution Checklist
1. **Locate the clicked cell**: Button I (row 3, column 3) with glyph g3.
2. **Check pre-click value**: Cell I is 1.
3. **Apply g3 rule**: Flip cell I from 1 to 0.
4. **Check neighbors**: Cell H (row 3, column 2) is the only neighbor, but no changes are applied.
5. **Update board state**: Only cell I changes from 1 to 0.

## Cautions
- Ensure the stencil for g3 is correctly applied (self stencil, no neighbors).
- Verify neighbor_table entries for (clicked=1, neighbor=0) and (clicked=1, neighbor=1).
- Confirm that no boundary effects alter the outcome.