# Predict Next Board State for Instance P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell (glyph g1, button I) with a known value (1) using observed transition rules.

## Possible Strategies
Apply glyph-specific transition rules based on the clicked cell's value (1) and glyph type (g1). Use the original board state to compute simultaneous changes, ensuring boundary clipping and no chained effects.

## Retrieved Lessons
- **state-prediction-p04-h19**: Confirms that clicking a g1 cell with value 1 flips only that cell to 0. No neighboring changes observed.
- **state-prediction-p04-h08**: Validates that g1 toggles itself only, while g2 and g3 have distinct neighbor rules. Boundary clipping applies.
- **state-prediction-p04-h13**: Confirms g1 toggles itself only, with no neighbor effects. Resolves conflicts in earlier observations.

## Execution Checklist
1. **Identify the clicked cell**: Button I (row 3, column 3), glyph g1, value 1.
2. **Apply the g1 rule for value 1**: Toggle the clicked cell (I) from 1 → 0. No other cells are affected.
3. **Update the board state**: Use the original board state (000101011) and apply the change to I (position 9) only.
4. **Enforce boundary clipping**: No out-of-bounds neighbor updates required for g1.
5. **Generate the new board state**: Replace the clicked cell's value and leave all others unchanged.

## Cautions
- Rules are derived from limited observations and may not generalize to untested scenarios (e.g., g1 with value 0).
- Ensure all changes are applied simultaneously using the original board state.
- Do not assume chained reactions or neighbor effects for g1 when value is 1.

Current observations and environment feedback always override this skill.