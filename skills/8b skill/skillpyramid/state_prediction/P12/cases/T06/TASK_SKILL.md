# Glyph Transition Prediction for g1 Click (Value 1)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell with value 1 using state-dependent toggle rules and boundary clipping.

## Possible Strategies
1. Confirm the clicked cell (F) has glyph g1 and pre-click value 1
2. Apply g1 transition rules for state 1: toggle itself and the cell to the right
3. Clip at boundaries (no right cell for column 3)
4. Generate new state using original board values

## Retrieved Lessons
- g1 state 1 toggles itself and right cell (if exists)
- Simultaneous updates use original board state
- Boundary clipping prevents out-of-range modifications

## Execution Checklist
- Verify clicked cell is F (row 2, column 3) with glyph g1
- Confirm pre-click value is 1 (board before click: 110111110)
- Identify right neighbor (non-existent for column 3)
- Toggle cell F (1 → 0) using original value
- Maintain other cells unchanged (A=1, B=1, C=0, D=1, E=1, G=1, H=1, I=0)
- Output new state: 110110110

## Cautions
- No diagonal interactions
- Use original board state for all calculations
- No chained clicks or intermediate states
- Boundary clipping prevents unintended modifications

Current observations and environment feedback always override this skill.