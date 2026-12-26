# Predict Board State for Instance P12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell (F, g1) with a pre-click value of 1 in a 3x3 grid using glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and pre-click value (1)
2. Apply the universal cell-flip operation (0↔1) for the clicked cell
3. Apply glyph-specific neighbor rules based on original state
4. Clip changes at board boundaries and apply updates simultaneously

## Retrieved Lessons
- **cell-value-flip**: Toggle the clicked cell's value (0↔1) as the base operation
- **state-prediction-p12-h09**: For g1 on 1, flip the clicked cell and its right neighbor (if within bounds)
- **state-prediction-p12-h06**: For g1 on 1, flip the clicked cell and its down neighbor (conflicting with h09)

## Execution Checklist
1. **Identify clicked cell**: Button F (row 2, column 3) with glyph g1
2. **Check pre-click value**: 1 (from board "110111110")
3. **Apply cell-value-flip**: Toggle F from 1→0
4. **Apply g1 rule for 1**: 
   - Based on h09 (stronger evidence): Flip right neighbor (column 4, out of bounds → no change)
   - Alternative h06 rule (down neighbor I): Not used due to conflicting evidence
5. **Clip at boundaries**: No effect on out-of-bounds cells
6. **Simultaneous update**: Use original board state for all changes

## Cautions
- Conflicting rules for g1 on 1 (right vs. down neighbor) require prioritizing observed evidence
- Ensure boundary clipping for all neighbor operations
- Always use original board state for simultaneous updates

Current observations and environment feedback always override this skill.