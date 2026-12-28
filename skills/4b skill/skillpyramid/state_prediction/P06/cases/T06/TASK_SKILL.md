# Predict Board After G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph on a 3x3 grid, considering neighbor transitions based on the clicked cell's original value.

## Possible Strategies
1. Identify the clicked cell (C) and confirm its glyph (g2).
2. Determine the stencil (neighbors) for cell C.
3. Apply transition rules for g2 with clicked value 1.
4. Compute the new board state using original values and neighbor_table.

## Retrieved Lessons
- **Glyph g2 rules**: When clicked, the cell flips and affects all neighbors based on their original values (state-prediction-p06-h19).
- **Neighbor effects**: For g2, all neighbors (up, down, left, right) are flipped based on their original values (state-prediction-p06-h19).
- **Board update**: Apply changes simultaneously using the original board state (glyph-driven-state-transition-management).

## Execution Checklist
1. **Identify the clicked cell**: C (row 1, column 3) with glyph g2.
2. **Check the clicked cell's value**: 1 (original value).
3. **Apply g2 rules**:
   - Flip the clicked cell (C) from 1 → 0.
   - Flip all neighbors (B and D) based on their original values.
     - B (original 1) → 0.
     - D (original 1) → 0.
4. **Update the board**:
   - Original state: 0 1 1 1 1 1 1 0 0.
   - After click: 0 0 0 0 1 1 1 0 0.

## Cautions
- Ensure neighbor boundaries are respected, clip out-of-bound neighbors, and apply rules simultaneously without chaining clicks.
- Verify that the final board matches the goal state for terminal reward.