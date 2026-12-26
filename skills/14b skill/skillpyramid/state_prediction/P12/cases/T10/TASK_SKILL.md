# Predict Board State for P12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific button (H) with glyph g3 and initial value 0 for instance P12.

## Possible Strategies
Apply the universal cell-value-flip operation first, then apply glyph-specific rules for g3 which only affects the clicked cell.

## Retrieved Lessons
- **cell-value-flip**: Provides atomic operation to toggle the clicked cell's value (0↔1)
- **state-prediction-p12-h09**: Confirms g3 has no neighbor effects regardless of pre-click value
- **state-prediction-p12-h14**: Validates that g3 only triggers cell flip with no neighbor changes

## Execution Checklist
1. Identify clicked cell H (row 3, column 2) with glyph g3
2. Confirm pre-click value is 0 from initial state "010010001"
3. Apply [reuse skill: cell-value-flip] to toggle H from 0→1
4. Apply g3 rules: No neighbor changes required
5. Construct new board state with only H updated

## Cautions
- Only the clicked cell (H) changes, no neighbors affected for g3
- Always use original board state for simultaneous updates
- Boundary clipping is not needed for this case as H has valid neighbors

Current observations and environment feedback always override this skill.