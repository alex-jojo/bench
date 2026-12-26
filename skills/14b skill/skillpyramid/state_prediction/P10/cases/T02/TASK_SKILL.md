# Predict Glyph State Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific glyph (g1, g2, g3) with known value, applying glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph and original value
2. Apply glyph-specific rules using the original board state
3. Update affected cells simultaneously without chained reactions

## Retrieved Lessons
- **toggle-clicked-cell-value**: Provides base operation for flipping cell values
- **state-prediction-p10-h05**: Confirms g3 rules: flip self and left neighbor if original value is 0
- **state-prediction-p10-h12**: Establishes glyph-specific neighbor interaction patterns

## Execution Checklist
1. **Identify clicked cell** (C in this case) and its original value (0)
2. **Verify glyph type** (g3 for button C)
3. **Apply g3 rule**:
   - If original value is 0: flip self and left neighbor (B)
   - If original value is 1: flip only self
4. **Use original board state** for all neighbor checks
5. **Clip at boundaries** (no left neighbor for column 1)
6. **Compute new state** with simultaneous updates

## Cautions
- Only g3 has conditional neighbor interactions based on original value
- All changes must be computed using original values before any updates
- No chained reactions or secondary clicks are allowed
- Left neighbor is column-1, right neighbor is column+1, etc.

Current observations and environment feedback always override this skill.