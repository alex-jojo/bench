# Board State Transition for P02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 0 in instance P02

## Possible Strategies
Apply the transition rule for g2 when clicked on 0: flip the clicked cell and its down neighbor (if in bounds)

## Retrieved Lessons
- From state-prediction-p02-h03: When a g2 cell is clicked with value 0, flip the cell itself and its down neighbor
- From state-prediction-p02-h12: g2 cells only affect themselves when clicked (but this was for value 1)
- From state-prediction-p02-h01: g2 cells flip only themselves when clicked on 1

## Execution Checklist
1. Confirm the clicked cell is D (row 2, column 1) with value 0
2. Identify the glyph as g2
3. Apply the rule: flip clicked cell (D) and its down neighbor (G)
4. Update the board state simultaneously using original values
5. Clip at boundaries (no effect here as G exists)

## Cautions
- Rules for g2 when clicked on 0 are based on limited evidence from state-prediction-p02-h03
- No evidence for neighbor effects when clicking g2 on 1
- Ensure boundary clipping is applied if down neighbor doesn't exist

Current observations and environment feedback always override this skill.