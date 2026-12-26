# Board State Prediction for g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with a known initial value (1) on a 3x3 grid.

## Possible Strategies
Apply glyph-specific transition rules for g3:
1. Identify the clicked cell (C) and its original value (1)
2. Determine affected neighbors (left neighbor B for edge column)
3. Apply simultaneous updates using original values

## Retrieved Lessons
- From state-prediction-p01-h11: When g3 cell is 1, flip itself and neighbor in direction away from edge (left for column 3)
- From state-prediction-p01-h18: g3 cell with 1 value flips itself and left neighbor (column 3 case)
- From state-prediction-p01-h03: Confirms g3=1 flips itself and left neighbor

## Execution Checklist
1. **Verify initial state**: Confirm board is "011001111" (A=0, B=1, C=1, D=0, E=0, F=1, G=1, H=1, I=1)
2. **Identify clicked cell**: Button C (row 1, column 3) with value 1
3. **Apply g3 rules for value=1**:
   - Flip clicked cell C (1→0)
   - Flip left neighbor B (1→0)
4. **Maintain other cells**: A, D, E, F, G, H, I remain unchanged
5. **Construct final state**: "000001111"

## Cautions
- Rules apply only to original values before click
- No chained effects or boundary clipping needed for this case
- Only B and C are modified; all other cells remain as in original state

Current observations and environment feedback always override this skill.