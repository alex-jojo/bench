# Predict Board State for Instance P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell (glyph g2, button H) with a known value (0) in instance P04.

## Possible Strategies
Apply glyph-specific transition rules to the original board state, considering the clicked cell's value (0/1) and its neighbors. Rules are derived from observed patterns in previous trajectories.

## Retrieved Lessons
- **state-prediction-p04-h16**: When a g2 cell is clicked and its value is 0, it toggles to 1 and no other cells are affected. This was observed when clicking F (g2, 0) in trajectory H16.
- **state-prediction-p04-h08**: For g2, toggling self and right neighbor regardless of value. However, this conflicts with h16's specific rule for value 0.
- **state-prediction-p04-h01**: When a g2 cell is 1, it toggles to 0 and the right neighbor to 1. This is consistent with h16's rule for value 1.

## Execution Checklist
1. **Identify the clicked cell**: Button H (row 3, column 2), glyph g2.
2. **Check the cell's value before the click**: Value is 0 (given in task instruction).
3. **Apply the g2 rule for value 0**: Toggle the cell to 1. No neighboring cells are affected.
4. **Update the board state**: Change H from 0 to 1. All other cells remain unchanged.
5. **Clip changes at board boundaries**: No out-of-bounds neighbors to update.

## Cautions
- Transition rules depend on the clicked cell's original value (0/1).
- Changes must be applied simultaneously to the original state.
- No chained clicks should be triggered.
- Conflicting rules exist for g2 when the value is 0 (e.g., h16 vs. h08). Prioritize h16's specific rule for value 0 based on direct evidence.

Current observations and environment feedback always override this skill.