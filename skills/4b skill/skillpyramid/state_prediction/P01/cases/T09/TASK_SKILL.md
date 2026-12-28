# Predict Board After Clicking g1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g1, applying flip and neighbor rules based on the original clicked value.

## Possible Strategies
1. Identify the clicked cell (A) and confirm its original value (1).
2. Apply the flip-cell rules for glyph g1, which flips the clicked cell and may affect neighbors based on the stencil.
3. Compute neighbor updates using the original board state before the click.

## Retrieved Lessons
- **flip-cell**: Handles cell flipping and neighbor modifications based on the glyph and cell state.
- **state-prediction-p01-h19**: Applies glyph-specific transitions by delegating to flip-cell for core flipping logic.

## Execution Checklist
- **Locate button A**: Confirm it is at row 1, column 1 with glyph g1.
- **Check clicked cell value**: Confirm it is 1 before the click.
- **Apply flip-cell rules**: Flip the clicked cell from 1 to 0.
- **Determine neighbor modifications**: For glyph g1, no neighbors are affected unless specified by a stencil (assumed self-stencil here).
- **Update board state**: Apply changes simultaneously using the original board state.

## Cautions
- Ensure neighbor modifications use original values, not updated ones.
- Avoid chained clicks; apply all changes simultaneously.
- Verify stencil boundaries to prevent out-of-bounds modifications.
- If the stencil for g1 is different, adjust neighbor modifications accordingly.