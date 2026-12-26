# Board Prediction for g2 Click on 0-Value Cell

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for 3x3 grid after clicking a g2 cell with value 0, following glyph-specific transition rules.

## Possible Strategies
Apply glyph-specific transition rules to original board state, considering cell value (0/1) and neighbor relationships. For g2 cells with value 0, toggle self and applicable neighbors (up and left), clipping at board boundaries.

## Retrieved Lessons
- **state-prediction-p06-h03**: Emphasizes checking cell value before applying glyph rules. For g2, clicking a 0 toggles self and cell above.
- **state-prediction-p06-h11**: Highlights importance of row/column relationships in transitions. For g2, clicking a 0 toggles self and two positions left.
- **state-prediction-p06-h19**: Shows that for g2, clicking a 0 toggles self, up, and left (if in bounds).

## Execution Checklist
1. **Identify clicked cell**: Button A (row 1, column 1), glyph g2, value 0.
2. **Apply g2 transition rule for 0**:
   - Toggle **self** (A).
   - Toggle **cell above** (invalid, clipped).
   - Toggle **cell to the left** (invalid, clipped).
3. **Update board state**:
   - Original state: `001101110` (A=0, B=0, C=1, D=1, E=0, F=1, G=1, H=1, I=0).
   - After toggle: A changes from 0→1, others remain unchanged.
4. **Final board state**: `101101110`.

## Cautions
- Transition rules for g2 when value=0 may vary across skills (e.g., some suggest toggling up/left, others suggest two left). This implementation assumes clipping at boundaries.
- Changes must be applied simultaneously using the original board state.
- Always verify neighbor positions to avoid out-of-bounds modifications.

Current observations and environment feedback always override this skill.