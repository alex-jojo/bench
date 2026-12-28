# Predict G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph cell with value 1, applying transition rules for g2 to the original board state.

## Possible Strategies
1. Identify the clicked cell (C) and confirm its value (1).
2. Apply g2 transition rules for clicked value 1, which affects the down neighbor (F).
3. Update the down neighbor (F) from 0 to 1 based on the original board state.
4. Leave the clicked cell's value unchanged (remains 1).

## Retrieved Lessons
- **state-prediction-p03-h20**: For g2, when clicked is 1, set up and down neighbors to 0/1 based on original state.
- **neighbor_table_00_01_10_11**: Use (clicked, neighbor) = (1, 0) to determine the final value for the down neighbor (F).

## Execution Checklist
- **Identify the clicked cell**: Confirm it is button C (row 1, column 3) with value 1.
- **Apply g2 transition rules**: 
  - Check if the clicked cell is 1.
  - For g2, set down neighbor (F) to 1 (original value 0).
  - Up neighbor is out of bounds, so no change.
- **Update the board**: 
  - Keep the clicked cell's value as 1.
  - Change F from 0 to 1.
  - All other cells remain unchanged.

## Cautions
- Ensure the stencil correctly identifies affected neighbors (down for g2).
- Apply updates simultaneously using the original board state.
- Do not flip the clicked cell's value (it remains 1).
- Verify that only the down neighbor is modified.