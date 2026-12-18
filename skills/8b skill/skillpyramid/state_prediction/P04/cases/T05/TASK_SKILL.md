# Predict Board State for P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell in the 3x3 grid using glyph-specific transition rules and simultaneous updates.

## Possible Strategies
1. Identify the clicked cell's glyph and value
2. Apply g1 transition rules using flip-cell-value operation
3. Update affected cells using neighbor_table logic
4. Generate final board state with simultaneous updates

## Retrieved Lessons
- g1 cells toggle themselves when clicked (state-prediction-p04-h12)
- No neighbor changes for g1 cells (state-prediction-p04-h18)
- Use original board state for all updates (state-prediction-p04-h05)
- Apply changes simultaneously (state-prediction-p04-h17)

## Execution Checklist
1. Confirm clicked cell is I (row 3, column 3) with value 1
2. Toggle cell I's value: 1 → 0
3. Verify no neighbor changes for g1 cell
4. Maintain original values for all other cells (A-H)
5. Output new board state: 000101010

## Cautions
- Assumes neighbor_table rules are applied correctly
- Requires exact glyph transition rules for g1
- No boundary effects for g1 cells
- Maintains simultaneous update rules

Current observations and environment feedback always override this skill.