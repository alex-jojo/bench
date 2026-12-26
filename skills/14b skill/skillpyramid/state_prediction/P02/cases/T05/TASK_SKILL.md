# Predict Board State After Clicking g3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 cell with value 1 in a 3x3 grid, applying glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and value (1)
2. Apply the rule: flipping the cell itself and its right neighbor (if in bounds)
3. Use original board state for simultaneous updates
4. Clip at boundaries (no effect for out-of-bound neighbors)

## Retrieved Lessons
- From state-prediction-p02-h01: g3 cells with value 1 flip themselves and their right neighbor when clicked
- From state-prediction-p02-h07: g3 cells with value 1 flip themselves and their right neighbor (if exists)
- Both sources confirm no neighbor effects for g3 when value is 0 (untested in this case)

## Execution Checklist
1. Confirm clicked cell is I (row 3, column 3) with value 1
2. Apply rule: flip cell I (value 1 → 0)
3. Check for right neighbor (column 4): out of bounds (3x3 grid)
4. Leave all other cells unchanged
5. Construct new board state from original values

## Cautions
- Only g3 cells with value 1 trigger neighbor effects (right neighbor)
- Boundary clipping applies: no effect for out-of-bound neighbors
- No evidence for g3 cells with value 0 (assume no effect)
- Rules apply simultaneously using original board state

Current observations and environment feedback always override this skill.