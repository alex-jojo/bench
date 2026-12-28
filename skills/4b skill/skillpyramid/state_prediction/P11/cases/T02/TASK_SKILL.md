# Predict Glyph Effect

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific glyph on a 3x3 grid, applying transition rules based on the clicked cell's value and glyph.

## Possible Strategies
1. Identify the clicked cell's glyph and value.
2. Apply the transition rules for the glyph and clicked value.
3. Update the board state according to the rules.
4. Return the new board state.

## Retrieved Lessons
- **base-cell-flip**: Flips a clicked cell's value between 0 and 1 without affecting neighbors.
- **state-prediction-p11-h16**: For glyph g3, flip the clicked cell and leave neighbors unchanged.

## Execution Checklist
1. **Locate the clicked cell**: Button H (row 3, column 2) has glyph g3 and current value 0.
2. **Determine glyph and value**: Glyph is g3, value is 0.
3. **Apply transition rules**: 
   - For glyph g3, flip the clicked cell (0 → 1).
   - No neighbors are affected.
4. **Update board state**: 
   - Original board: 110000001 (A=1, B=1, C=0, D=0, E=0, F=0, G=0, H=0, I=1).
   - After flipping H: 110000011.

## Cautions
- Ensure the rules are applied to the original board state, not the updated one.
- Verify that the clicked cell's value is checked before applying transitions.
- Confirm that the clicked cell is within bounds and follows the stencil rules.