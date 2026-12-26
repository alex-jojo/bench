# State Prediction for g3 Click on 3x3 Grid

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a g3 cell with value 1 on a 3x3 grid using observed transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and value (1)
2. Apply the g3 transition rule: flip the clicked cell and the cell directly above it
3. Clip changes at board boundaries (no cell above row 1)
4. Use original board state for all calculations

## Retrieved Lessons
- From **state-prediction-p04-h08**: Clicking a g3 cell flips the clicked cell and the cell directly above it (row-1, same column). This was observed when clicking E (row 2) which flipped D (row 1).
- From **state-prediction-p04-h20**: When a g3 cell is clicked with value 1, it flips itself and the cell above. This matches observed behavior in H08.
- From **state-prediction-p04-h11**: Conflicting rule for g3 (left neighbor) but this was based on a 0-value click. The problem statement clarifies that 0 and 1 clicks can have different effects.

## Execution Checklist
1. Confirm the clicked cell is C (row 1, column 3) with glyph g3 and value 1
2. Check for a cell above C (row 1 has no cell above)
3. Flip the clicked cell (C) from 1 → 0
4. Do not flip any neighbor (no cell above row 1)
5. Apply changes to the original board state: `101001101` → `100001101`

## Cautions
- Do not assume neighbor effects for g3 when the clicked cell is in row 1
- Rules for g3 when clicked on 0 are untested and should not be assumed
- Always use the original board state for calculations (no chained clicks)

Current observations and environment feedback always override this skill.