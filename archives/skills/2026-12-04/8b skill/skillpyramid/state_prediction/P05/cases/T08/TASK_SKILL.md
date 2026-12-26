# Predict Board State After g3 Click (0 Value)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 cell with value 0 in a 3x3 grid using glyph-specific transition rules.

## Possible Strategies
1. Verify the clicked cell's glyph (g3) and value (0) before applying rules
2. Apply g3 transition rules for 0 value: toggle itself and the cell to the right
3. Calculate new states for all cells using the original board configuration
4. Clip boundary changes and preserve other cells

## Retrieved Lessons
- From state-prediction-p05-h06: g3 toggles itself and right cell when value is 0
- From state-prediction-p05-h17: Use original board state for simultaneous updates
- From state-prediction-p05-h10: Handle boundary cases (no right cell for column 3)

## Execution Checklist
- **Verify Glyph**: Confirm clicked cell E has glyph g3
- **Check Value**: Confirm cell E value is 0 before click
- **Apply Rule**: Toggle cell E and cell F (right neighbor)
- **Boundary Check**: Cell F is within bounds (column 3)
- **Simultaneous Update**: Apply changes using original board state 111101101
- **Clip Edges**: No further neighbors for cell F

## Cautions
- Ensure all changes are applied simultaneously using the original board state
- Clip boundary cells to prevent out-of-range errors
- Verify the clicked cell's value before applying transition rules
- Do not trigger chained clicks or modify unintended cells

Current observations and environment feedback always override this skill.