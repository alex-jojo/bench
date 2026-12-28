# Button Click State Prediction for g3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking glyph g3 on cell E (row 2, column 2) with initial state 011001011.

## Possible Strategies
1. Identify glyph and cell value
2. Apply g3 transition rules based on cell value
3. Calculate neighbor updates using base-cell-flip mechanism
4. Generate new board state using original values

## Retrieved Lessons
- Base-cell-flip: Toggles clicked cell (0 ↔ 1) without neighbor changes
- g3 rules: Only affects neighbors when cell value is 1
- Neighbor stencil definitions: Up, down, left, right neighbors

## Execution Checklist
1. Confirm clicked cell is E (glyph g3, value 0)
2. Apply base-cell-flip: Toggle E from 0 → 1
3. Check if g3 rules apply: Cell value is 0 → no neighbor changes
4. Update board state using original values:
   - A=0, B=1, C=1, D=0, E=1, F=1, G=0, H=1, I=1
   - Final state: 011011011

## Cautions
- Rules apply independently of goal
- Simultaneous updates using original board
- Boundary clipping: Neighbors are unaffected
- Neighbor stencil definitions must be explicitly checked
- Terminal reward depends on matching target state 001111001

Current observations and environment feedback always override this skill.