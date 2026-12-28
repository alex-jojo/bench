# Predict Board After Clicking Glyph g3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking glyph g3 on cell G (row 3, column 1) with the initial state "110001101".

## Possible Strategies
1. Identify the glyph of the clicked cell (g3) and its current value (1).
2. Apply the transition rule for glyph g3 when the clicked cell is 1.
3. Update the clicked cell and its right neighbor based on the rule.

## Retrieved Lessons
- **Glyph g3 Rule**: When clicked cell is 1, flip the clicked cell and set the right neighbor to 0 (based on observed trajectory in state-prediction-p02-h12).
- **Board State Order**: Read cells in A B C D E F G H I order, left to right and top to bottom.

## Execution Checklist
1. **Identify the clicked cell**: Cell G (row 3, column 1) has glyph g3 and value 1.
2. **Apply the rule for g3 with clicked=1**:
   - Flip the clicked cell (G) from 1 → 0.
   - Set the right neighbor (H) to 0.
3. **Update the board state** using the original values before the click:
   - Original state: A=1, B=1, C=0, D=0, E=0, F=1, G=1, H=0, I=1.
   - After click: G=0, H=0.
4. **Resulting board state**: A=1, B=1, C=0, D=0, E=0, F=1, G=0, H=0, I=1.

## Cautions
- Ensure the rule for g3 is correctly applied, especially for edge cases.
- Verify that the right neighbor is within bounds (H is valid as it is column 2).
- The rule is based on observed trajectory and may vary in untested scenarios.