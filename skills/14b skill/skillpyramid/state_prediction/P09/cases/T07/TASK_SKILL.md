# Board State Prediction for Instance P09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell with a given glyph and value in a 3x3 grid.

## Possible Strategies
1. Identify the clicked cell's glyph and value from the board state
2. Apply the glyph-specific transition rule based on observed patterns
3. Calculate simultaneous updates using original board values
4. Clip changes at board boundaries

## Retrieved Lessons
- **state-prediction-p09-h08** provides clear rules for g2: when clicked with value 1, flip self and left neighbor (if exists)
- **state-prediction-p09-h03** confirms this with evidence of g2 clicks flipping self and left neighbor when value is 1
- **state-prediction-p09-h17** notes conditional neighbor flips but this case matches the simpler rule
- **state-prediction-p09-h20** shows consistent pattern for g2: self and left neighbor flips when value is 1

## Execution Checklist
1. **Identify clicked cell**: Button C (row 1, column 3)
2. **Check value**: 1 (from initial state 101111001)
3. **Apply g2 rule for value 1**:
   - Flip self (C)
   - Flip left neighbor (B)
4. **Calculate new values**:
   - Original B = 0 → 1
   - Original C = 1 → 0
5. **Leave other cells unchanged** (no other neighbors affected)
6. **Construct new board state**: 110111001

## Cautions
- Rules are based on observed patterns from retrieved skills
- No neighbor effects for up, right, or down directions for g2 in this case
- All changes apply simultaneously using original values
- Boundary checks confirm no out-of-bounds neighbors

Current observations and environment feedback always override this skill.