# Predict Glyph Effect

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph-specific cell, applying transition rules based on the clicked cell's value and neighbors.

## Possible Strategies
1. Identify the clicked cell's glyph and value.
2. Apply glyph-specific transition rules to determine neighbor updates.
3. Compute the final board state after applying all changes.

## Retrieved Lessons
- **cell-flip-base**: Flips the clicked cell's state (0 ↔ 1).
- **state-prediction-p12-h08**: Applies glyph-specific neighbor rules for g2: if the cell is 1, flip the right neighbor.
- **state-prediction-p12-h11**: Applies glyph-specific neighbor rules for g2: if the cell is 1, flip up and left neighbors.

## Execution Checklist
1. **Identify the clicked cell**: Button D (row 2, column 1) has glyph g2 and original value 1.
2. **Apply base flip**: Flip the clicked cell (D) from 1 to 0.
3. **Apply glyph-specific rules for g2**: 
   - If the cell is 1, flip the right neighbor (E) from 1 to 0.
   - If the cell is 1, flip the up neighbor (B) from 0 to 1.
4. **Simultaneously update all cells**: Use the original board state (100110011) to compute changes.
5. **Clip at boundaries**: Ignore out-of-bounds neighbors.
6. **Verify final state**: Ensure no unintended changes to non-clicked cells.

## Cautions
- Ensure stencil boundaries are respected (e.g., no up neighbor for row 1).
- Avoid chained clicks; apply all changes simultaneously.
- Verify neighbor_table_00_01_10_11 is applied correctly based on original values.
- Use the original board state for all calculations.