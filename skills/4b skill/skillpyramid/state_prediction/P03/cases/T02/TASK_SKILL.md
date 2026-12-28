# Predict Board After Click

This skill predicts the board state after clicking a specific glyph based on transition rules. It applies the rules for the clicked glyph, considering the original board state and neighbor interactions.

## Purpose
Determine the next board state after clicking a glyph (g2) on a 3x3 grid, applying transition rules for the glyph and its neighbors.

## Possible Strategies
1. Identify the clicked cell's glyph and value.
2. Apply the transition rules for the glyph, considering the clicked cell's original value.
3. Update the clicked cell and its neighbors based on the rules.

## Retrieved Lessons
- **cell-value-flip**: Flip the clicked cell's value (0 ↔ 1) independently of its glyph or neighbors.
- **state-prediction-p03-h03**: Use state transition rules for glyphs g1, g2, and g3 with cell value flip operation.
- **state-prediction-p03-h02**: Reuse cell-value-flip for core flipping logic in state transitions.

## Execution Checklist
1. **Identify clicked cell**: Button F (row 2, column 3) with glyph g2.
2. **Check clicked cell value**: Original value is 1.
3. **Apply glyph-specific rules for g2**:
   - Clicked cell (F) is flipped from 1 to 0.
   - Neighbors affected: Up (E), Down (I), and Left (E).
   - Neighbors E (0) and I (0) are updated to 1 based on the rules.
4. **Update board state**:
   - A:0, B:0, C:1, D:1, E:1, F:0, G:1, H:1, I:1.

## Cautions
- Ensure the stencil for the glyph (g2) correctly identifies affected neighbors.
- Verify that neighbor updates are based on original values before the click.
- Confirm that the board state is updated simultaneously using the original board values.