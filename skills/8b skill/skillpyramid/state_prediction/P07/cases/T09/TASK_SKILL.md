# Predict Board State After G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with initial value 0 using toggle and transition rules.

## Possible Strategies
1. Confirm the clicked cell (B) is g3 glyph with initial value 0
2. Toggle cell state from 0 to 1 using toggle-cell-state
3. Apply g3 transition rule for value 0: toggle left neighbor (A)
4. Compute new board state with clipped boundaries

## Retrieved Lessons
- toggle-cell-state: Toggles clicked cell's state (0 ↔ 1) without affecting neighbors
- state-prediction-p07-h08: For g3, value 0 → toggle left neighbor
- state-prediction-p07-h19: Apply glyph-specific rules after state inversion

## Execution Checklist
- Verify clicked cell B is g3 glyph with value 0
- Toggle cell B from 0 → 1
- Toggle left neighbor A from 0 → 1
- Keep all other cells unchanged
- Ensure changes apply simultaneously using original board state

## Cautions
- Transition rules depend on original cell value (0 vs 1)
- Neighboring cell interactions are determined by original state
- No direct command execution possible with empty action space

Current observations and environment feedback always override this skill.