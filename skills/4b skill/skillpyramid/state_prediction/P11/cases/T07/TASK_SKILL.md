# Predict Board After Clicking g2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g2 when the clicked cell is 1, applying transition rules for neighbors.

## Possible Strategies
1. Identify the clicked cell (E) and its glyph (g2).
2. Check the clicked cell's value (1).
3. Apply transition rules for glyph g2 with value 1.
4. Update the clicked cell and neighbors according to the stencil and neighbor_table.

## Retrieved Lessons
- **base-cell-flip**: Flipping a clicked cell's value between 0 and 1 without affecting neighbors.
- **state-prediction-p11-h10**: For g2 and g3, no neighbor changes when clicked.
- **state-prediction-p11-h02**: Apply glyph-specific rules for cell flipping.

## Execution Checklist
1. **Locate the clicked cell**: Button E (row 2, column 2) has glyph g2.
2. **Check clicked cell value**: The value is 1.
3. **Apply base-cell-flip**: Flip the clicked cell from 1 to 0.
4. **Check neighbor rules**: For g2, no neighbor changes are applied.
5. **Update board state**: Only the clicked cell (E) changes from 1 to 0. All other cells remain unchanged.

## Cautions
- Ensure neighbor_table is applied correctly based on the clicked cell's value and neighbor's original value.
- Clip at board boundaries and avoid chained clicks.
- Verify that the final board state matches the expected outcome after applying all rules.