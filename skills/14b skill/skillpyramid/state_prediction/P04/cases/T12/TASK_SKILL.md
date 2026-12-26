# Predict Next Board State for Instance P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell with known glyph and value in a 3x3 grid using transition rules for glyphs g1, g2, and g3.

## Possible Strategies
1. Identify the clicked cell's glyph and original value (0 or 1).
2. Apply the glyph-specific transition rule based on the original value.
3. Update the clicked cell and affected neighbors simultaneously using the original board state.
4. Clip changes at board boundaries (no out-of-bounds neighbors).

## Retrieved Lessons
- **state-prediction-p04-h08**: For glyph g2, clicking a **value 1** cell flips the **clicked cell** and the **right** and **down-left** neighbors. If out-of-bounds, only valid neighbors are updated.
- **state-prediction-p04-h11**: For glyph g2, clicking a **value 0** cell flips the **clicked cell** and its **right neighbor**.
- **state-prediction-p04-h18**: For glyph g2, the rule for **value 1** is **untested**, but some skills suggest flipping the **clicked cell** and its **right neighbor**.

## Execution Checklist
1. **Identify the clicked cell**:
   - Button: H (row 3, column 2)
   - Glyph: g2
   - Original value: 1 (from initial observation)

2. **Apply the transition rule for g2 with value 1**:
   - **Flipping the clicked cell (H)**: 1 → 0
   - **Flipping the right neighbor (I)**: 0 → 1
   - **Down-left neighbor**: Row 3, column 2 → down-left would be row 4, column 1 (invalid), so **no change**

3. **Update the board state**:
   - Original board: 001001010 (A-I)
   - After changes: 
     - H (position 8) becomes 0
     - I (position 9) becomes 1
     - All other cells remain unchanged

4. **Final board state**: 001001001

## Cautions
- **Glyph g2 rules for value 1** are **partially observed** (some skills suggest different neighbor effects). This prediction assumes the rule from **state-prediction-p04-h08** (right and down-left neighbors).
- **Boundary clipping** is applied (no changes for out-of-bounds neighbors).
- **No chained clicks** or intermediate rewards are considered.
- **Unresolved cases** (e.g., g2 on value 1 with different neighbor effects) may require additional observations.

Current observations and environment feedback always override this skill.