# Button Click State Prediction for P08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the next board state after clicking a button with glyph g3 when the clicked cell is 0, following the transition rules for this configuration.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and value (0)
2. Apply base toggle to the clicked cell (A)
3. Toggle the right neighbor (B) based on g3 rule for clicked=0
4. Maintain all other cells unchanged
5. Generate the new board state using original values for simultaneous updates

## Retrieved Lessons
- **toggle-cell-value**: Flips clicked cell value (0↔1) as base operation
- **state-prediction-p08-h14**: For g3, when clicked=0, toggle cell to the right
- **state-prediction-p08-h16**: Glyph-specific rules apply with boundary clipping

## Execution Checklist
1. Confirm clicked cell is A (row 1, column 1) with glyph g3
2. Verify initial value of A is 0 (from "011010001")
3. Apply base toggle to A: 0 → 1
4. Toggle right neighbor B (original value 1): 1 → 0
5. Maintain all other cells (C-I) at their original values
6. Generate new state: 1 0 1 0 1 0 0 0 1 → "101010001"

## Cautions
- Assumes rules[g3] applies when clicked=0 (toggle right neighbor)
- Respects board boundaries (no right neighbor for column 3)
- Uses original values for all calculations
- No chained clicks or delayed effects

Current observations and environment feedback always override this skill.