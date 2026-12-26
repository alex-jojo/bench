# Predict Board State for Instance P09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell (I) with glyph g1 and value 1 on a 3x3 grid.

## Possible Strategies
1. Identify the clicked cell's glyph and value
2. Apply the transition rule for g1 when value is 1
3. Flip the clicked cell and its valid neighbors (right and down)
4. Clip changes at board boundaries

## Retrieved Lessons
- From state-prediction-p09-h11: When g1 is clicked with value 1, it flips itself, right neighbor, and down neighbor if they exist.
- From state-prediction-p09-h08: For g1 with value 1, flip self and cell below (if exists).
- From state-prediction-p09-h03: When g1 is 1, flip self, right, and down neighbors (1→0).

## Execution Checklist
1. Confirm the clicked cell is I (row 3, column 3) with value 1
2. Apply g1 rule for value 1: flip self, check for right (column 4) and down (row 4) neighbors
3. Since both right and down neighbors are out of bounds, only flip the clicked cell
4. Update the board state: change I (position 9) from 1 to 0

## Cautions
- Always use original board values for simultaneous updates
- Boundary clipping is critical for edge cells
- No chained clicks or neighbor updates beyond grid limits

Current observations and environment feedback always override this skill.