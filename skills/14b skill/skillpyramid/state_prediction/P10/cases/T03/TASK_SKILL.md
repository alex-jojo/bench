# Predict Board State for P10 g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 board state after clicking a g3 button (I) with a known initial state (100101000) and clicked cell value (0).

## Possible Strategies
1. Toggle the clicked cell's value (0 → 1) using the `toggle-clicked-cell-value` operation
2. Apply g3-specific neighbor transformation rules based on original value (0)
3. Compute new board state using original values and boundary clipping

## Retrieved Lessons
- Use `toggle-clicked-cell-value` for base cell flipping (from state-prediction-p10-h12)
- For g3: When original value is 0, flip left neighbor (from state-prediction-p10-h08)

## Execution Checklist
1. Confirm initial board state: 100101000 (A=1, B=0, C=0, D=1, E=0, F=1, G=0, H=0, I=0)
2. Identify clicked cell: I (row 3, column 3) with original value 0
3. Toggle I's value (0 → 1) using atomic toggle operation
4. Flip left neighbor (H) from 0 → 1 (since original value was 0 and glyph is g3)
5. Apply changes simultaneously using original values
6. Clip at board boundaries (no left neighbor for column 1)
7. Final board state: 100101011

## Cautions
- Only apply neighbor transformation when original value was 0
- Always use original values for all calculations
- Boundary clipping prevents modifying non-existent cells
- No chained clicks or additional transformations

Current observations and environment feedback always override this skill.