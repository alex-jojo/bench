# Board State Prediction for g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g3 cell with value 0, applying transition rules to the original board state.

## Possible Strategies
1. Identify the clicked cell (E) and its glyph (g3)
2. Confirm the original value (0) of the clicked cell
3. Apply g3 transition rules for value 0: flip the cell only
4. Compute the new board state using original values

## Retrieved Lessons
- For g3 cells: 
  - Value 0 → flip cell only (no neighbor interactions)
  - Value 1 → flip cell and right neighbor
- Boundary handling: Right neighbor of column 3 is ignored

## Execution Checklist
- Verify clicked cell is E (row 2, column 2) with glyph g3
- Confirm original value is 0 (from board state 101000101)
- Apply rule: flip cell E from 0 → 1
- Maintain other cells unchanged (A=1, B=0, C=1, D=0, F=0, G=1, H=0, I=1)
- Output new state: 101010101

## Cautions
- No neighbor interactions required for g3 value 0
- Ensure simultaneous update using original board state
- No chained effects or intermediate rewards apply

Current observations and environment feedback always override this skill.