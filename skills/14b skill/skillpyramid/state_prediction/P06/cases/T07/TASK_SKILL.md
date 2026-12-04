# Board State Prediction for P06 (g2 Click)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 1 on Instance P06.

## Possible Strategies
Apply glyph-specific transition rules to clicked cell and neighbors, using original board state for simultaneous updates.

## Retrieved Lessons
- **state-prediction-p06-h03**: Contains glyph-specific transition patterns for g2 (0→1 flips self and above, 1→0 untested)
- **state-prediction-p06-h11**: Includes neighbor update logic for g2 (1→0 flips self and right, 0→1 flips self and two left)
- **state-prediction-p06-h19**: Defines value-dependent rule application (g2: 1→0 toggles self and left, 0→1 toggles self, up, and left)

## Execution Checklist
1. **Identify clicked cell**: H (row 3, column 2) with value 1
2. **Apply g2 rule for value 1**: Toggle self (H) and left neighbor (G)
   - H: 1 → 0
   - G: 0 → 1
3. **Clip changes at board boundaries**: No out-of-bounds modifications
4. **Update board state** using original values for all cells

## Cautions
- Transition rules for g2 when value=1 are partially observed (h19 shows self+left toggle)
- Conflicting rules exist in retrieved skills (some suggest self+right for g2=1)
- Always use original board state for simultaneous updates
- Boundary clipping applies to all neighbor modifications

Current observations and environment feedback always override this skill.