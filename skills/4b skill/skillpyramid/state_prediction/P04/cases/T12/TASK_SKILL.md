# Predict G2 Click State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g2, applying transition rules based on the clicked cell's value and neighbor interactions.

## Possible Strategies
1. Identify the clicked cell (H) and confirm its glyph (g2).
2. Check the clicked cell's pre-click value (1).
3. Apply the transition rules for g2 with value 1: flip the clicked cell and affect the right neighbor.
4. Update the board state using the original values and neighbor interaction logic.

## Retrieved Lessons
- **g2 Rule**: When clicked on a cell with value 1, flip the cell to 0 and affect the right neighbor (state-prediction-p04-h03).
- **Neighbor Interaction**: Right neighbor is flipped based on the original values (state-prediction-p04-h03).
- **Boundary Handling**: Out-of-bounds neighbors are clipped (state-prediction-p04-h03).

## Execution Checklist
- **Identify Clicked Cell**: H (row 3, column 2) with glyph g2.
- **Check Pre-Click Value**: H is 1.
- **Apply g2 Rule**: 
  - Flip H from 1 → 0.
  - Flip right neighbor I (original 0 → 1).
- **Update Board**: 
  - Original state: 001001010.
  - After click: H becomes 0, I becomes 1.
  - New state: 001001001.

## Cautions
- Assumes the right neighbor is affected and within bounds.
- No data for g2 when clicked on a 0 cell.
- Boundary conditions (e.g., edge cells) are respected by clipping out-of-bounds neighbors.