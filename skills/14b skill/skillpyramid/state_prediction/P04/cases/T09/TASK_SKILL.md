# Predict Glyph Transition for Instance P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State-transition prediction for 3x3 board with glyphs g1, g2, g3, applying rules based on clicked cell value and glyph type

## Possible Strategies
1. Identify clicked button's glyph and original value (0 or 1)
2. Apply glyph-specific transition rules using original board state
3. Calculate new values for affected cells using neighbor tables
4. Generate new board state string with simultaneous updates

## Retrieved Lessons
- **g1**: Flip only the clicked cell regardless of value (state-prediction-p04-h08)
- **g2**: If clicked cell is 1, flip self and right/down-left neighbors (state-prediction-p04-h08)
- **g3**: Flip clicked cell and cell above (state-prediction-p04-h08) or left neighbor (state-prediction-p04-h11) - resolved by board boundary clipping

## Execution Checklist
1. Verify clicked cell (A) is glyph g3 with value 0
2. Apply g3 rule: flip clicked cell and cell above
   - For A (row 1, column 1): no cell above exists
3. Flip A from 0 → 1
4. Leave all other cells unchanged
5. Generate new board state string: 110110010

## Cautions
- Boundary clipping applies to edge cells (no above/left neighbors)
- Rules apply simultaneously using original board state
- No chained clicks or intermediate rewards
- Rule conflicts resolved by prioritizing observed evidence from state-prediction-p04-h08

Current observations and environment feedback always override this skill.