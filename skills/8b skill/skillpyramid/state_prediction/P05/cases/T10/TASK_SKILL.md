# Board State Prediction for g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a g1 glyph button with a known pre-click value of 0, using glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and value (0)
2. Apply the g1 transition rule: flip the cell only
3. Calculate the new state using the original board configuration

## Retrieved Lessons
- For g1 glyph with value 0: Flip the clicked cell only (no neighbor interactions)
- Use the original board state for all calculations
- Boundary conditions are automatically handled by the rules

## Execution Checklist
- Confirm clicked cell is B (row 1, column 2) with value 0
- Apply g1 rule: flip cell B from 0 to 1
- Maintain all other cells unchanged
- Verify final state matches transition rules

## Cautions
- Ensure no neighbor interactions occur for g1 when value is 0
- Verify the original board state is used for all calculations
- No chained effects or intermediate rewards are considered

Current observations and environment feedback always override this skill.