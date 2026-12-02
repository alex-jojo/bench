# Skill: Predict Board State After g3 Click (Value 0)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 cell with value 0 in the P05 benchmark, applying glyph-specific transition rules to the original board state.

## Possible Strategies
1. Confirm the clicked cell (E) has glyph g3 and value 0.
2. Apply the g3 transition rule for value 0: toggle the clicked cell and the cell to the right.
3. Use the original board state (101000101) for simultaneous updates.
4. Clip changes at board boundaries and leave other cells unchanged.

## Retrieved Lessons
- **state-prediction-p05-h06**: For g3 cells with value 0, toggle the cell and the cell to the right (e.g., D→E in previous examples).
- **state-prediction-p05-h10**: g3 transitions depend on cell value; 0 triggers toggling of self and right neighbor.
- **state-prediction-p05-h17**: Use original board state for simultaneous updates; no chained interactions.

## Execution Checklist
- **Verify Clicked Cell**: Confirm cell E (row 2, column 2) has glyph g3 and value 0.
- **Apply Rule**: Toggle cell E (0→1) and cell F (0→1) based on g3 rule for value 0.
- **Preserve Other Cells**: Ensure cells A, B, C, D, G, H, I remain unchanged.
- **Boundary Check**: Cell F is in column 3 (rightmost column for 3x3 grid), so no further right neighbor exists.

## Cautions
- **Original State Dependency**: Always use the board state *before* the click for calculations.
- **No Chained Effects**: Only E and F are modified; no ripple effects to other cells.
- **Boundary Handling**: If the cell were in column 3 (e.g., I), only itself would toggle. Here, F is valid.

Current observations and environment feedback always override this skill.