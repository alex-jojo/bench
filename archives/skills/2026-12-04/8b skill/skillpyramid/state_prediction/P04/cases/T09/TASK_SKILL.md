# Glyph Transition Prediction for g3 Click (P04)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with value 0, applying state-dependent neighbor toggling rules with boundary clipping.

## Possible Strategies
1. Verify clicked cell (A) has glyph g3 and value 0
2. Apply g3 transition rule for 0 value: toggle cell itself and right neighbor (B)
3. Construct new board state using original values from "010110010"

## Retrieved Lessons
- Use state-dependent neighbor toggling for g3: 0 value toggles cell and right neighbor
- Clip at boundaries: right neighbor of A (column 1) is valid (cell B)
- Apply changes simultaneously using original board state

## Execution Checklist
- Confirm clicked cell A has glyph g3 and value 0 (original state: A=0)
- Toggle cell A (0 → 1) and right neighbor B (1 → 0) based on g3 rule for 0 value
- Keep all other cells unchanged (C=0, D=1, E=1, F=0, G=0, H=1, I=0)
- Output new state: 100110010

## Cautions
- Ensure all changes use original board state (before click)
- Do not trigger chained clicks or modify unclicked cells
- Verify right neighbor exists for column 1 (cell B is valid)
Current observations and environment feedback always override this skill.