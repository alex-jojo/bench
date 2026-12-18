# Predict Board State After g2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g2 and value 0, applying value-specific neighbor interaction rules using the original board state.

## Possible Strategies
1. Confirm the clicked cell (C) has glyph g2 and value 0 from the initial observation.
2. Apply g2's value-dependent rules: flip the clicked cell only (no neighbor interactions).
3. Compute the new board state using the original values for simultaneous updates.

## Retrieved Lessons
- **cell-flipping-with-glyph-value-neighbor-interaction**: For g2 with value 0, only the clicked cell is flipped. Neighbors remain unchanged.
- **state-prediction-p06-h17**: Ensure neighbor interactions use original values, not updated ones. Edge cells (like C in this case) have no left or up neighbors.

## Execution Checklist
1. **Verify Glyph and Value**: Confirm cell C has glyph g2 and value 0 (initial observation: "before": "000011011").
2. **Apply Flip Rule**: Since value is 0, flip cell C (original value 0 → 1). No neighbor interactions required.
3. **Construct New State**: Replace cell C's value in the original board state with 1. Other cells remain unchanged.
   - Original board: 000011011 → New board: 001011011.
4. **Boundary Check**: Cell C (row 1, column 3) has no left or up neighbors, so no additional updates.

## Cautions
- Do not apply neighbor interactions for g2 when value is 0.
- Ensure all updates use the original board state (before the click) for consistency.
- Verify the new state matches the expected format (ABCDEFGHI order).

Current observations and environment feedback always override this skill.