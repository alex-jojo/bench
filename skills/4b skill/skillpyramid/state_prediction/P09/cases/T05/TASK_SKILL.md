# Predict G1 Click Board State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph cell with value 0, applying glyph-specific neighbor modifications.

## Possible Strategies
1. Identify the clicked cell (E) and confirm its glyph (g1) and value (0).
2. Apply the g1 glyph rule for value 0: flip the clicked cell and its right neighbor.
3. Leave the down neighbor unchanged.
4. Update the board state simultaneously using the original values.

## Retrieved Lessons
- **state-prediction-p09-h02**: Applies g1 glyph rules with value-dependent neighbor modifications.
- **state-prediction-p09-h07**: Delegates g1 glyph handling to the base cell-flip skill.

## Execution Checklist
- **Identify cell E**: Confirm it is at row 2, column 2 (position 5 in "ABCDEFGHI").
- **Check glyph and value**: Verify glyph is g1 and clicked value is 0.
- **Apply flip**: Toggle clicked cell E from 0 → 1.
- **Modify right neighbor**: Flip cell F from 1 → 0.
- **Skip down neighbor**: Leave cell G (down neighbor) unchanged at 1.
- **Update board**: Apply changes simultaneously using original board state "011001100".

## Cautions
- Ensure neighbor_table rules for g1 and value 0 are correctly applied.
- Verify stencil applies to all four neighbors (right and down).
- Boundary checks: Cell F (right of E) exists, cell G (down of E) exists.
- No chained clicks or additional modifications.