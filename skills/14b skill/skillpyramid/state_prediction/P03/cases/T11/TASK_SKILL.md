# Predict Board State for Instance P03

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after a single click operation on a 3x3 grid with glyphs g1, g2, and g3, using glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked button's glyph and its pre-click value (0 or 1).
2. Apply the glyph's transition rule for the detected value.
3. Update the board state using original values and boundary clipping.

## Retrieved Lessons
- **state-prediction-p03-h08** confirms that clicking a g1 cell with value 1 flips the cell itself, its right neighbor, and its down neighbor (if within bounds).
- **state-prediction-p03-h05** clarifies that g1 on 1 affects right and down neighbors, while g2 always flips only the clicked cell.
- **state-prediction-p03-h09** provides specific examples for g1 (flipping right neighbor) and g3 (only self-flip).

## Execution Checklist
1. **Identify the clicked cell**: Button H (row 3, column 2) with glyph g1.
2. **Check pre-click value**: The value is 1 (from the input "before": "111010111").
3. **Apply g1 rule for value 1**:
   - Flip the clicked cell (H).
   - Flip the right neighbor (I).
   - Down neighbor (row 4) is out of bounds, so no change.
4. **Update board state**:
   - Original board: A B C D E F G H I = 1 1 1 0 1 0 1 1 1
   - After flipping H (1→0) and I (1→0): 1 1 1 0 1 0 1 0 0

## Cautions
- Rules for g1 on 0 and g3 on 0 are untested in this instance.
- Boundary clipping must be applied (no changes for out-of-bounds neighbors).
- Rules apply simultaneously using original values, not updated ones.

Current observations and environment feedback always override this skill.