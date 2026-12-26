# Predict Board State for P11-g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 board state after clicking a g1 cell with original value 0 on instance P11, following glyph-specific transition rules.

## Possible Strategies
Apply glyph-specific transition rules for g1: toggle clicked cell (0→1) and flip the cell directly below (if within bounds), using original board state for simultaneous updates.

## Retrieved Lessons
- **cell-toggle-self**: Provides base mechanism for cell value inversion (0↔1)
- **state-prediction-p11-h04**: Confirms g1 clicked on 0 toggles self and cell below
- **state-prediction-p11-h17**: Validates neighbor interaction rules for g1 in column 3

## Execution Checklist
1. Confirm clicked cell is g1 with original value 0 (button F)
2. Toggle clicked cell using [reuse skill: cell-toggle-self] (F: 0→1)
3. Identify cell directly below F (button I at row 3, column 3)
4. Flip I's value using original state (I: 0→1)
5. Leave all other cells unchanged
6. Apply changes simultaneously using original board state

## Cautions
- Only applicable when clicked cell is g1 with original value 0
- No neighbor interactions for g1 when clicked on 1
- Boundary checks required for down neighbor (I is valid in this case)
- Changes must be applied simultaneously using original values

Current observations and environment feedback always override this skill.