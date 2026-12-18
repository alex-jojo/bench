# Board State Prediction for g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a g1 glyph button with a known pre-click value of 0, following glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and pre-click value (0)
2. Apply g1 transition rules: flip the cell only when value is 0
3. Compute simultaneous state updates using the original board state

## Retrieved Lessons
- **board-transition-rules-g1-g2-g3**: g1 with value 0 flips only the clicked cell; no neighbor interactions required

## Execution Checklist
- Verify clicked cell is H (row 3, column 2) with glyph g1
- Confirm pre-click value is 0
- Apply rule: flip H from 0 to 1
- Keep all other cells unchanged
- Output new board state: 111010110

## Cautions
- Ensure no neighbor interactions occur for g1 when value is 0
- Maintain simultaneous updates using original board state
- Boundary conditions are already handled by the rule (no down neighbor for H in this case)

Current observations and environment feedback always override this skill.