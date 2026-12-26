# Predict Board State for P11 g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 board state after clicking a cell with glyph g3, using glyph-specific transition rules and a shared atomic toggle operation.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and its original value (1)
2. Apply the g3 rule for value 1: toggle only the clicked cell
3. Use the cell-toggle-self operation for the core flip
4. Leave all other cells unchanged

## Retrieved Lessons
- **cell-toggle-self**: Core operation to flip the clicked cell's value (0↔1) without affecting neighbors
- **state-prediction-p11-h04**: Confirmed that g3 with value 1 only toggles itself
- **state-prediction-p11-h11**: Boundary checks confirm no neighbor interactions for g3 when value is 1

## Execution Checklist
1. Confirm the clicked cell is A (position 1) with value 1
2. Use [reuse skill: cell-toggle-self] to flip A's value from 1→0
3. Verify no neighbor changes are required for g3 when clicked value is 1
4. Construct new board state with only A flipped

## Cautions
- Do not assume neighbor interactions when g3 is clicked on 1
- Always use original board state for simultaneous updates
- Boundary checks confirm no right neighbor for A (column 1)

Current observations and environment feedback always override this skill.