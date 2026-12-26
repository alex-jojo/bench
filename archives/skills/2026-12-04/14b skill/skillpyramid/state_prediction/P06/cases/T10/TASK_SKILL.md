# Predict Next State for P06 - g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for a 3x3 grid after clicking a g3 cell with known transition rules

## Possible Strategies
Apply glyph-specific transition rules based on clicked cell value (0/1) and neighboring cell positions, using original board state for simultaneous updates

## Retrieved Lessons
- **state-prediction-p06-h03** confirms that clicking a g3 cell toggles its value (0→1 or 1→0) without affecting other cells
- **state-prediction-p06-h11** establishes that g3 always toggles itself regardless of its initial value
- **state-prediction-p06-h18** documents that g3 toggles itself when it is 1, but this skill's evidence shows it toggles regardless of value

## Execution Checklist
1. Confirm the clicked cell (B) has glyph g3 and value 0
2. Apply the g3 transition rule: toggle the clicked cell's value
3. Clip changes at board boundaries (no out-of-bounds modifications)
4. Update the board state with all changes applied simultaneously
5. Verify no other cells are affected

## Cautions
- Transition rules for g3 are consistent across all observed cases
- No evidence of neighbor effects for g3 clicks
- Always use original board state for simultaneous updates
- Boundary clipping must be enforced for all operations

Current observations and environment feedback always override this skill.