# Predict Glyph Effect

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after applying glyph-specific rules to a clicked cell, considering neighbor transformations and simultaneous updates.

## Possible Strategies
1. Identify the clicked cell's glyph and original state.
2. Apply the core cell flip operation (0 ↔ 1) for the clicked cell.
3. Apply glyph-specific neighbor rules based on the stencil and neighbor_table.
4. Update the board state simultaneously using the original board values.

## Retrieved Lessons
- **cell-flip-base**: Core operation for flipping the clicked cell's state.
- **state-prediction-p12-h08**: Glyph-specific rules for g1, g2, and g3.
- **neighbor_table_00_01_10_11**: Neighbor transformation logic for (clicked, neighbor) pairs.

## Execution Checklist
1. **Identify the clicked cell**: Button B (row 1, column 2) has glyph g1 and original value 1.
2. **Apply core flip**: Toggle the clicked cell from 1 → 0.
3. **Determine stencil**: For g1, the stencil affects right (C) and down (E) neighbors.
4. **Apply neighbor rules**:
   - For right neighbor (C, original value 0): Use neighbor_table_00_01_10_11 with (clicked=1, neighbor=0) → 1.
   - For down neighbor (E, original value 0): Use neighbor_table_00_01_10_11 with (clicked=1, neighbor=0) → 1.
5. **Simultaneous update**: Apply all changes using the original board state, ignoring boundaries.

## Cautions
- Ensure neighbor stencils respect board boundaries.
- Only apply rules based on original board values before updates.
- Verify that the clicked cell's value is flipped (0 ↔ 1).
- Confirm neighbor transformations match the glyph-specific rules.

Current observations and environment feedback always override this skill.