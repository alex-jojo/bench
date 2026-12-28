# Predict Glyph g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g3 cell with value 1, applying transition rules for cell flip and neighbor updates.

## Possible Strategies
1. Identify the clicked cell (E) and its glyph (g3).
2. Check the clicked cell's original value (1).
3. Apply glyph g3 rules: flip the clicked cell (1 → 0), and leave up and right neighbors unchanged.
4. Calculate new board state using original values.

## Retrieved Lessons
- **cell-value-flip**: Flip the clicked cell's value (0 ↔ 1) independently of neighbors.
- **state-prediction-p03-h08**: g3 cells flip only if the cell is 1.
- **state-prediction-p03-h20**: For g3, flip the clicked cell and leave up and right neighbors unchanged.

## Execution Checklist
1. **Locate clicked cell E**: Row 2, column 2 (value 1, glyph g3).
2. **Flip clicked cell E**: Original value 1 → new value 0.
3. **Check neighbors**:
   - Up (B, row 1, column 2): remains 1.
   - Right (F, row 2, column 3): remains 1.
   - Left (D, row 2, column 1): remains 1.
   - Down (H, row 3, column 2): remains 0.
4. **Apply updates**: Only E is flipped; neighbors remain unchanged.

## Cautions
- Ensure neighbor updates use original board values.
- Verify stencil boundaries (no out-of-bounds changes).
- Avoid chained clicks; apply all changes simultaneously.
- Glyph g3 rules apply only to the clicked cell and specified neighbors.