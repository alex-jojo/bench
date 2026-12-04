# State Prediction for Instance P07 - Click on g3 (Button B)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell (B) with glyph g3 when its value is 0, using glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's value (0) and glyph (g3)
2. Apply the glyph-specific rule for g3 when value is 0
3. Toggle the clicked cell and its left neighbor (if exists)
4. Apply changes simultaneously using the original board state

## Retrieved Lessons
- From **state-prediction-p07-h16**: 
  - For g3, if the clicked cell is 0, toggle itself and the cell to the left (if exists)
  - When no left neighbor exists (e.g., column 1), only toggle the clicked cell
- From **state-prediction-p07-h15**: 
  - For g3, clicking toggles the cell and its left neighbor regardless of value
  - Evidence shows clicking B (g3, value 0) toggled B and A

## Execution Checklist
1. **Verify initial board state**: A=0, B=0, C=0, D=0, E=1, F=0, G=0, H=1, I=0
2. **Identify clicked cell**: Button B (row 1, column 2), value 0, glyph g3
3. **Apply g3 transition rule for value 0**:
   - Toggle B (0 → 1)
   - Toggle left neighbor A (0 → 1)
4. **Clip changes at board boundaries** (no out-of-bounds effects)
5. **Apply all changes simultaneously** using the original board state

## Cautions
- Neighbor effect rules for g3 may vary between retrieved skills (some suggest toggling only when value is 1)
- Ensure boundary clipping (e.g., no left neighbor for column 1)
- Changes are applied simultaneously using the original board state, not updated values

Current observations and environment feedback always override this skill.