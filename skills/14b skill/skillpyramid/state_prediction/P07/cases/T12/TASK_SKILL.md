# Predict Board State After g1 Click on P07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell (button G) with value 1 on instance P07, following glyph-specific rules.

## Possible Strategies
Apply the cell-self-toggle rule for g1 cells, which toggles the clicked cell's value (0↔1) without affecting neighbors. Use the original board state for simultaneous updates and clip changes at board boundaries.

## Retrieved Lessons
- **cell-self-toggle**: Toggle clicked cell's value (0↔1) without affecting neighbors.
- **state-prediction-p07-h16**: Confirms g1 toggles itself when clicked, with no neighbor effects observed.
- **state-prediction-p07-h19**: Explicitly states g1 toggles its value regardless of initial state.

## Execution Checklist
1. **Identify clicked cell**: Button G (row 3, column 1) with glyph g1.
2. **Check initial value**: The board before click is "010101100" (cells A-I: 0,1,0,1,0,1,1,0,0). Cell G is the 7th character (index 6) with value 1.
3. **Apply glyph rule**: For g1, toggle the clicked cell's value (1 → 0) using cell-self-toggle.
4. **Update board state**: Change cell G from 1 to 0, leaving all other cells unchanged.
5. **Final board state**: "010101000" (cells A-I: 0,1,0,1,0,1,0,0,0).

## Cautions
- Assumes no neighbor effects for g1 clicks, based on limited observations.
- Does not account for potential glyph-specific behavior when cell value is 0 (untested for g1).
- Always use the original board state for simultaneous updates and clip at boundaries.

Current observations and environment feedback always override this skill.