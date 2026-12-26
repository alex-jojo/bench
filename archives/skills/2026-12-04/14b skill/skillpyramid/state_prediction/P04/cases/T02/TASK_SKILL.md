# Predict Next Board After Clicking g2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State transition prediction for a 3x3 grid when clicking a g2 glyph with a known cell value (1 in this case).

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors, using the original board state and cell value to determine changes. For g2, toggle the clicked cell and its right neighbor if within bounds.

## Retrieved Lessons
- **state-prediction-p04-h08**: Confirmed that clicking a g2 cell with value 1 toggles itself and its right neighbor (e.g., clicking B toggles B and C).
- **state-prediction-p04-h16**: Observed that clicking a g2 cell with value 1 toggles itself and its right neighbor (e.g., clicking B toggles B and C).
- **state-prediction-p04-h06**: Confirmed that clicking a g2 cell toggles itself and its right neighbor regardless of original value.

## Execution Checklist
1. **Identify clicked cell**: Button B (row 1, column 2), glyph g2, value 1.
2. **Apply g2 rule**: Toggle clicked cell (B) and its right neighbor (C).
   - Original values: B=1, C=1.
   - After toggle: B=0, C=0.
3. **Maintain other cells**: All other cells remain unchanged.
4. **Construct new board state**: Replace B and C with new values.

## Cautions
- Ensure changes are applied simultaneously using the original board state (before the click).
- Respect board boundaries (no out-of-bounds neighbor updates).
- Differentiate between 0/1 cell values for same glyph (g2 toggles neighbors only when value is 1 in some observations).

Current observations and environment feedback always override this skill.