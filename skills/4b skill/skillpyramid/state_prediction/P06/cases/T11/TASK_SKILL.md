# Predict Board After Clicking g1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell, applying glyph-specific transition rules to the clicked cell and its neighbors.

## Possible Strategies
1. Identify the clicked cell (G) and confirm its glyph (g1).
2. Retrieve the transition rules for glyph g1.
3. Apply the rules to the clicked cell and its neighbors (D and H).
4. Compute the new board state using the original values and rule outcomes.

## Retrieved Lessons
- **Glyph g1 rules**: When clicked on 1, flip the cell and no neighbors are affected (from "state-prediction-p06-h09").
- **Neighbor handling**: Only valid neighbors (right and down) are considered for g1 when clicked on 0, but no neighbors for 1 (from "state-prediction-p06-h17").

## Execution Checklist
1. **Locate the clicked cell**: G (row 3, column 1) with glyph g1.
2. **Check the clicked cell's value**: 1 (original value).
3. **Apply g1 rules for value 1**: 
   - Flip G from 1 → 0.
   - No neighbors (H and D) are affected.
4. **Update the board**: 
   - Original state: 011011110.
   - New state: 011011010.

## Cautions
- Ensure the original board state is used for all updates.
- Verify that the stencil (neighbors) is correctly identified for the clicked cell.
- No chained clicks or delayed updates.