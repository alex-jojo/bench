# Predict Board State After g2 Click (Value 0)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 0 in the P07 benchmark, applying glyph-specific transition rules.

## Possible Strategies
1. Confirm the clicked cell (H) has glyph g2 and value 0.
2. Apply transition rules for g2 when clicked value is 0.
3. Calculate the new board state using the original pre-click values.

## Retrieved Lessons
- **state-prediction-p07-basic-flip**: Toggles the clicked g2 cell without modifying neighbors.
- **state-prediction-p07-h10**: For g2, use basic-flip for universal cell flipping when value is 0.
- **state-prediction-p07-h19**: Glyph-specific rules for g2 require neighbor interactions based on value.

## Execution Checklist
1. **Confirm Glyph**: Button H has glyph g2 (row 3, column 2).
2. **Check Value**: Pre-click value of H is 0.
3. **Apply Rule**: For g2 with value 0, flip the clicked cell using basic-flip (0 → 1).
4. **Boundary Handling**: H is in the bottom row (row 3), so no down neighbors. Only flip H itself.
5. **Simultaneous Update**: Apply changes using the original board state (000011101).

## Cautions
- Assumes no additional neighbor interactions for g2 when value is 0.
- Verify the clicked cell is within bounds and follows basic-flip constraints.
- No chained effects or delayed updates; all changes are applied simultaneously.

Current observations and environment feedback always override this skill.