# Predict Glyph g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph cell with value 0, applying glyph-specific transition rules to neighbors.

## Possible Strategies
1. Identify the clicked cell (F) and confirm its glyph (g1) and value (0).
2. Determine the original values of the clicked cell and its neighbors.
3. Apply the transition rules for g1 based on the neighbor_table_00_01_10_11.
4. Update the board state with the new values.

## Retrieved Lessons
- base-cell-flip: Flips the clicked cell's value between 0 and 1.
- state-prediction-p11-h07: For g1, when the clicked cell is 0, neighbors that were 1 are set to 0.

## Execution Checklist
1. **Identify Clicked Cell**: Confirm the clicked cell is F (row 2, column 3) with glyph g1 and value 0.
2. **Determine Neighbors**: 
   - Up: C (row 1, column 3) → value 0
   - Down: I (row 3, column 3) → value 0
   - Left: E (row 2, column 2) → value 1
3. **Apply Transition Rules**:
   - Clicked cell F: Flip from 0 → 1.
   - Neighbors:
     - E (1) → set to 0 (per g1 rules for 0 clicked).
     - C and I (0) → remain 0.
4. **Update Board State**:
   - New values: A=1, B=1, C=0, D=0, E=0, F=1, G=0, H=1, I=0.
   - Final board: "110001010".

## Cautions
- Ensure neighbor boundaries are clipped.
- Use original board values for calculations.
- Avoid chained clicks.
- Verify that only neighbors affected by g1 rules are modified.