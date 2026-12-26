# State Prediction for g2 Toggle at Position E

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 board state after clicking glyph g2 (button E) with original value 1, following glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and original value (1)
2. Apply the g2 transition rule for value=1 (self-toggle only)
3. Use original board state for simultaneous updates
4. Clip changes at board boundaries

## Retrieved Lessons
- From cell-toggle-self: Toggle the clicked cell's value (0↔1) independently of neighbors
- From state-prediction-p11-h04: For g2 clicked on 1, only the clicked cell is toggled
- From state-prediction-p11-h13: Self-toggle is always handled by the atomic operation, with no neighbor interactions for g2

## Execution Checklist
1. Confirm the clicked cell is E (row 2, column 2) with original value 1
2. Apply [reuse skill: cell-toggle-self] to flip E from 1→0
3. Verify no neighbor interactions are required for g2 when clicked on 1
4. Construct new board state using original values with only E toggled
5. Ensure all other cells (A, B, C, D, F, G, H, I) remain unchanged

## Cautions
- This rule only applies when g2 is clicked on value 1 (not 0)
- No neighbor interactions occur for g2 in this scenario
- Always use original board state for simultaneous updates
- Boundary clipping is not needed for this case

Current observations and environment feedback always override this skill.