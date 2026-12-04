# Board State Prediction for Instance P06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a specific cell with a known glyph and value for instance P06.

## Possible Strategies
1. Identify the glyph of the clicked cell (g1 in this case)
2. Check the cell's value before the click (0 in this case)
3. Apply the glyph-specific rule for g1 when the cell is 0
4. Apply changes simultaneously using the original board state
5. Clip changes at board boundaries

## Retrieved Lessons
- From state-prediction-p06-h03: When a g1 cell is 0 and clicked, it flips to 1 and the cell to the right (if in bounds) flips to 0.
- From state-prediction-p06-h18: g1 cells toggle themselves and their right neighbor regardless of value, but this skill focuses on the 0→1 transition.
- From state-prediction-p06-h11: Conflicting rules for g1 were observed, but the most consistent pattern with the given data is the 0→1 toggle with right neighbor 0.

## Execution Checklist
1. **Verify Initial State**: Confirm the board before click is "111001001" (A=1, B=1, C=1, D=0, E=0, F=1, G=0, H=0, I=1)
2. **Identify Clicked Cell**: Button G (row 3, column 1) with glyph g1 and value 0
3. **Apply g1 Rule for 0**: 
   - Toggle G from 0→1
   - Set right neighbor H to 0 (even if already 0)
4. **Clip at Boundaries**: No effect beyond column 3
5. **Compute New State**: 
   - G=1, H=0, all other cells unchanged
6. **Final Board**: "111001101" (A=1, B=1, C=1, D=0, E=0, F=1, G=1, H=0, I=1)

## Cautions
- This rule applies only when clicking a g1 cell with value 0
- Always use the original board state for simultaneous updates
- Do not assume chained clicks or additional effects
- Boundary clipping is critical - right neighbor of column 3 is ignored
- This prediction assumes the rule from state-prediction-p06-h03, which may conflict with other observed patterns in different trajectories

Current observations and environment feedback always override this skill.