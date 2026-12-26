# Glyph State Conditional Toggle for Instance P02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after a single click on a cell in Instance P02's 3x3 grid, applying glyph-specific conditional toggle rules based on the clicked cell's original value (0/1).

## Possible Strategies
1. Identify the clicked cell's glyph (g1/g2/g3) and original value (0/1)
2. Apply glyph-specific toggle rules:
   - g1: Toggle cell itself, and cell below if original value was 1
   - g2: Toggle cell itself only
   - g3: Toggle cell itself, and cell to the right if original value was 1
3. Apply all changes simultaneously using original board state
4. Clip changes at board boundaries (no out-of-bounds toggles)

## Retrieved Lessons
- **glyph-state-conditional-toggle**: Core logic for handling conditional neighbor effects based on pre-click value
- **state-prediction-p02-h15**: Specific rules for g1 (toggle cell below when original value is 1), g2 (no neighbor effects), and g3 (toggle cell to the right when original value is 1)
- **state-prediction-p02-h18**: Confirmation that g2 has no neighbor effects regardless of value
- **state-prediction-p02-h03**: Detailed examples of g1 behavior (cell below toggle) and g3 behavior (cell right toggle)

## Execution Checklist
1. **Verify input state**: Confirm the current board state is "111011010" (A=1, B=1, C=1, D=0, E=1, F=1, G=0, H=1, I=0)
2. **Identify clicked cell**: Button F (position 6 in A-I order), which is a g1 glyph with original value 1
3. **Apply g1 rule for original value 1**:
   - Toggle F (position 6) from 1 → 0
   - Toggle cell below F (I, position 9) from 0 → 1
4. **Boundary check**: I is in the last row (row 3), so no cell below it - this toggle is valid
5. **Apply changes simultaneously**: Use original state values for all calculations
6. **Final state**: A=1, B=1, C=1, D=0, E=1, F=0, G=0, H=1, I=1 → "111010011"

## Cautions
- Only apply changes based on original board state before any toggles
- Do not trigger chained clicks or apply changes sequentially
- g2 has no neighbor effects regardless of original value
- For g1 and g3, neighbor toggles only occur when original value was 1
- Boundary clipping prevents out-of-bounds operations (e.g., no cell below row 3 or right of column 3)

Current observations and environment feedback always override this skill.