# Predict Board State After g3 Click (Value 1)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 cell with value 1, applying transition rules that flip the clicked cell and its left neighbor.

## Possible Strategies
1. Confirm the clicked cell (B) has glyph g3 and value 1
2. Apply g3 transition rule for value 1: flip the clicked cell and its left neighbor
3. Calculate new board state using original values

## Retrieved Lessons
- For g3 glyph, clicking a 1 flips the cell itself and the left neighbor (from state-prediction-p07-h10)
- Changes are applied simultaneously using the original board state (from task instructions)
- Boundary handling ensures neighbors outside the board are ignored

## Execution Checklist
- Verify button B (row 1, column 2) has glyph g3 and value 1
- Apply rule: flip clicked cell (B) and left neighbor (A)
- Calculate new values using original board state: 
  - Original A=0 → new A=1
  - Original B=1 → new B=0
  - All other cells remain unchanged
- Output new board state: 100101010

## Cautions
- Assumes neighbor_table_00_01_10_11 follows basic-flip logic for g3
- Only applies to g3 glyph with value 1
- No chained clicks or delayed effects
Current observations and environment feedback always override this skill.