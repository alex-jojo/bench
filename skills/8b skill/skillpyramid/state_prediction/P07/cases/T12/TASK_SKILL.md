# Predict Board State After Clicking g1 Cell (Value 1)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g1 that has a pre-click value of 1, following the transition rules for g1 cells.

## Possible Strategies
1. Confirm the clicked cell (G) has glyph g1 and original value 1
2. Toggle the clicked cell's state using the toggle-cell-state skill
3. Apply g1-specific transition rules to toggle adjacent cells (up and down)
4. Clip out-of-bounds neighbor interactions
5. Apply all changes simultaneously using the original board state

## Retrieved Lessons
- **toggle-cell-state** (state-prediction-p07-h09): Invert clicked cell's state (0 ↔ 1) without affecting neighbors
- **state-prediction-p07-h06**: 
  - For g1 cells with value 1: Toggle self, up, and down neighbors
  - Boundary clipping: Ignore out-of-bounds neighbors
  - Apply changes based on original board state

## Execution Checklist
- Verify clicked cell is G (row 3, column 1) with glyph g1
- Confirm original value is 1 (before click)
- Toggle cell G from 1 → 0 using toggle-cell-state
- Toggle cell F (up neighbor) from 1 → 0
- Leave cell H (down neighbor) unchanged (out of bounds)
- Keep all other cells unchanged
- Apply changes simultaneously using original board state (010101100)

## Cautions
- Transition rules depend on original value (not updated value)
- Boundary clipping is required for out-of-bounds neighbors
- No actual execution possible with empty action_space
- g1 rules assume up/down toggling; left/right behavior not defined
- Verify neighbor existence before applying transition rules

Current observations and environment feedback always override this skill.