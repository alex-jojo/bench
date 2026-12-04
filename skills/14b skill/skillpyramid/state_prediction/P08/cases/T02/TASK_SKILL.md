# Predict Board State After g1 Click on 0-Value Cell

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 board state after clicking a g1 cell with value 0 in instance P08, following glyph-specific transition rules

## Possible Strategies
1. Toggle the clicked cell's value using the toggle-cell-value operation
2. Apply g1-specific neighbor rules based on pre-click value
3. Update the board with simultaneous changes using original state

## Retrieved Lessons
- From toggle-cell-value: Base mechanism for flipping cell values between 0 and 1
- From state-prediction-p08-h18: When g1 cell is 0, flip directly below (if within bounds)
- From state-prediction-p08-h06: Confirmed that g1 cell value 0 triggers downward neighbor flip

## Execution Checklist
1. Confirm clicked cell is g1 and has value 0
2. Toggle clicked cell's value (0 → 1) using toggle-cell-value operation
3. Identify cell directly below (row+1, same column)
4. If cell below exists (within bounds), toggle its value (1 → 0)
5. Apply all changes simultaneously using original board state
6. Leave all other cells unchanged

## Cautions
- Must use original board state for simultaneous updates
- Must clip changes at board boundaries (no cell below row 3)
- Cannot assume rules for untested scenarios (e.g., g1 on 1-value cell)
- Must differentiate between 0 and 1 click scenarios for same glyph

Current observations and environment feedback always override this skill.