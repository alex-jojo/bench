# Predict G2 Click Effect for Instance P07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph cell with value 0 on a 3x3 grid, applying the known transition rules for glyph g2

## Possible Strategies
Apply the glyph-specific transition rules for g2: when a g2 cell is clicked and its value is 0, it flips to 1 and no neighbors are affected. This follows from the observed evidence in state-prediction-p07-h08 and state-prediction-p07-h05.

## Retrieved Lessons
- From "state-prediction-p07-h08": When a g2 cell is clicked and its value is 0, it flips to 1 and no neighbors are affected.
- From "state-prediction-p07-h05": Clicking a g2 cell with value 0 only affects the clicked cell itself.

## Execution Checklist
1. Confirm the clicked cell is A (row 1, column 1) with value 0
2. Identify the glyph as g2
3. Apply the rule: flip the clicked cell (A) from 0 to 1
4. Leave all neighboring cells unchanged
5. Construct the new board state string with the updated value

## Cautions
- This rule applies only to g2 cells with value 0. If the cell had value 1, the right neighbor would also be affected.
- Ensure no chained clicks are triggered as per the task rules.
- The board state must be updated simultaneously using the original values before any changes.

Current observations and environment feedback always override this skill.