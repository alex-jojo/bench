# Glyph-Based State Prediction for P06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a glyph-based button, applying transition rules for specific glyphs and neighbor interactions.

## Possible Strategies
1. Identify the clicked cell's glyph (g1/g2/g3) and original value.
2. Apply glyph-specific transition rules, considering neighbor effects.
3. Update the board state using original values and neighbor_table rules.

## Retrieved Lessons
- **Glyph g2 rules**: When clicked, the cell flips (0→1, 1→0) and all neighbors are flipped based on their original values.
- **Neighbor effects**: Neighbors are flipped if their original value is 0 (to 1) or 1 (to 0).

## Execution Checklist
1. **Locate the clicked cell**: H (row 3, column 2) with glyph g2.
2. **Check the clicked cell's value**: 1 (original value).
3. **Apply glyph-specific rules**:
   - **Flip the clicked cell**: 1 → 0.
   - **Flip all neighbors** based on their original values:
     - **Up (E)**: 1 → 0.
     - **Left (G)**: 0 → 1.
     - **Right (I)**: 0 → 1.
4. **Update the board state** using original values:
   - New state: A=0, B=1, C=0, D=1, E=0, F=0, G=1, H=0, I=1.
   - Final board: 010100101.

## Cautions
- Ensure neighbor boundaries are respected and neighbor_table is applied using original values, not updated ones.
- Verify that all rules are applied consistently, especially for edge cases.