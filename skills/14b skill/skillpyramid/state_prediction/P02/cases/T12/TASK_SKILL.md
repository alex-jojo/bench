# Predict Board State After Clicking Glyph g3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell (G) with glyph g3 and value 1 in instance P02.

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors based on pre-click values, using simultaneous updates per original board state.

## Retrieved Lessons
- **state-prediction-p02-h03**: For g3, clicking a cell with value 1 flips the cell itself and its right neighbor (if in bounds).
- **state-prediction-p02-h07**: Confirms that g3 with value 1 flips itself and right neighbor (e.g., clicking G flips G and H).
- **state-prediction-p02-h04**: Supports flipping g3 cell and right neighbor when value is 1.

## Execution Checklist
1. **Identify the clicked cell**: Button G (row 3, column 1) with glyph g3 and value 1.
2. **Check the clicked cell's value**: Confirmed as 1.
3. **Apply g3 rule for value 1**: Flip the clicked cell (G) and its right neighbor (H).
4. **Clip at boundaries**: No down neighbor for G (bottom row), so only flip G and H.
5. **Update board simultaneously** using original values:
   - Original board: `101001110` (A=1, B=0, C=1, D=0, E=0, F=1, G=1, H=1, I=0)
   - After flipping G (1→0) and H (1→0): New state is `101001000`.

## Cautions
- Ensure the rule for g3 (value 1) is correctly applied to flip self and right neighbor.
- Boundary clipping applies: no effect on cells outside the board.
- Do not assume rules for unobserved cases (e.g., g3 with value 0).

Current observations and environment feedback always override this skill.