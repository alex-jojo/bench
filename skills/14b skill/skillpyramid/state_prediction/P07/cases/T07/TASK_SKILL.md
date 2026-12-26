# Predict G3 Click Effect for Instance P07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 cell (button B) with value 1 on a 3x3 grid using glyph-specific transition rules

## Possible Strategies
1. Locate clicked cell B (row 1, column 2) and verify its initial value of 1
2. Apply g3 transition rule: when value is 1, flip self and cell above (if exists)
3. Use original board state to compute simultaneous updates
4. Generate final board state string

## Retrieved Lessons
- **state-prediction-p07-h08** provides precise rules: g3 with value 1 flips self and cell above
- **self-toggle** confirms single-cell flipping mechanics when no neighbors are affected
- **state-prediction-p07-h05** supports boundary checks (no cell above B in row 1)

## Execution Checklist
1. Confirm initial board state: 010101010 (A=0, B=1, C=0, D=1, E=0, F=1, G=0, H=1, I=0)
2. Identify clicked cell B (g3, value 1)
3. Apply g3 rule for value 1: 
   - Flip B (1 → 0)
   - Check for cell above B (row 0, column 2) - boundary check fails, no change
4. Leave all other cells unchanged
5. Generate new board state: 000101010

## Cautions
- Only applies to instance P07 with given transition rules
- Assumes no chained clicks or additional rules
- Boundary checks required for neighbor effects

Current observations and environment feedback always override this skill.