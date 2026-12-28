# Predict Glyph Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after applying a glyph-specific transition rule to a clicked cell, considering neighbor interactions and value flips.

## Possible Strategies
1. Identify the glyph of the clicked cell (g1, g2, or g3).
2. Determine the clicked cell's value (0 or 1).
3. Apply glyph-specific transition rules based on the clicked cell's value.
4. Compute neighbor updates using the neighbor_table and original board state.
5. Generate the new board state after all transitions.

## Retrieved Lessons
- **state-prediction-p11-h07**: For glyph g1, when the clicked cell is 1, flip the cell and set neighbors that were 1 to 0.
- **base-cell-flip**: Flip the clicked cell's value (0 ↔ 1) independently of neighbors.
- **state-prediction-p11-h02**: Apply glyph-specific rules for g1, g2, and g3 with neighbor interactions.

## Execution Checklist
1. **Identify the clicked cell**: Button B (row 1, column 2) has glyph g1.
2. **Check the clicked cell's value**: The initial board state is "110110110", so B is 1.
3. **Apply glyph-specific rules for g1**: 
   - Flip the clicked cell from 1 to 0.
   - For neighbors (A, C, E), set any neighbor that was 1 to 0.
4. **Compute neighbor updates**:
   - Original neighbors: A=1, C=0, E=1.
   - After update: A=0, C=0, E=0.
5. **Generate the new board state**:
   - A: 0, B: 0, C: 0, D: 1, E: 0, F: 0, G: 1, H: 1, I: 0 → "000100110".

## Cautions
- Ensure neighbor_table is applied correctly based on the clicked cell's value.
- Respect board boundaries and clip at edges.
- Verify that glyph rules account for cell value differences (0 vs. 1).
- Current observations and environment feedback always override this skill.