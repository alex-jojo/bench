# Predict Glyph Effect

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g3, considering the original value and neighbor effects.

## Possible Strategies
1. Identify the clicked cell's glyph and original value.
2. Apply the glyph's transition rules to the cell and its neighbors.
3. Compute the new board state using the original state before the click.

## Retrieved Lessons
- **cell-flip-operation**: Handles cell and neighbor updates based on glyph rules.
- **state-prediction-p10-h09**: Delegates to cell-flip-operation for glyph transitions.

## Execution Checklist
1. **Identify the clicked cell**: Button I (row 3, column 3) has glyph g3.
2. **Check the cell's original value**: The clicked cell (I) is 0.
3. **Apply g3 rules**: 
   - Flip the clicked cell (I) from 0 → 1.
   - Check left neighbor (H) and down neighbor (out of bounds).
   - Left neighbor (H) is 1 (original value), so no flip.
   - Down neighbor is out of bounds, so no change.
4. **Update the board**: 
   - Original state: 001110110.
   - After changes: 001110111.

## Cautions
- Use the original board state for all calculations.
- Clip at board boundaries; ignore out-of-bounds neighbors.
- No intermediate rewards or chained clicks.
- Assume glyph rules are correctly applied as per the benchmark description.