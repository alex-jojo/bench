# Predict G3 Click State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g3 cell, applying flip rules and neighbor effects based on the original board state.

## Possible Strategies
1. Identify the clicked cell (I) and confirm its glyph (g3) and value (1).
2. Apply the g3 transition rules: flip the clicked cell (1 → 0), and check left/down neighbors for updates.
3. Use the original board state to compute neighbor effects.

## Retrieved Lessons
- **cell-flip-operation**: Handles cell and neighbor transitions for g3. For g3, when clicked on 1, the cell flips to 0 and no neighbors are changed.
- **state-prediction-p10-h09**: Applies glyph-specific rules for g3, ensuring neighbor effects are calculated using original values.
- **state-prediction-p10-h11**: Uses button click mechanics to delegate to cell-flip-operation for consistency.

## Execution Checklist
1. **Identify the clicked cell**: Button I (row 3, column 3) has glyph g3.
2. **Check the clicked cell's original value**: 1.
3. **Apply glyph g3 rules**: 
   - Clicked cell (I) flips from 1 → 0.
   - Left neighbor (H) is 1 (original value), so no change.
   - Down neighbor is out of bounds (clipped).
4. **Update the board state**: 
   - Original state: 000011011.
   - After click: 000011010.

## Cautions
- Ensure neighbor effects are applied using original values, not updated ones.
- Avoid chained clicks and boundary clipping.
- Verify that g3 rules are correctly applied for the clicked cell's value (1).