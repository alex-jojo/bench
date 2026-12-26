# State Prediction for g1 Click on Instance P11

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 board state after clicking a g1 glyph (cell F) with a 0 value on instance P11, following glyph-specific transition rules.

## Possible Strategies
1. Toggle the clicked cell (F) using the cell-toggle-self operation
2. Apply glyph-specific neighbor interaction for g1 (flip cell below if exists)
3. Apply all changes simultaneously using original board state values
4. Clip at board boundaries and leave other cells unchanged

## Retrieved Lessons
- **cell-toggle-self**: Core operation to flip the clicked cell's value (0↔1)
- **state-prediction-p11-h04**: For g1 clicked on 0, flip the cell directly below (if within bounds)
- **state-prediction-p11-h13**: Ensures atomic toggle reuse pattern for glyphs with neighbor interactions

## Execution Checklist
1. Confirm the clicked cell (F) has value 0
2. Toggle F's value from 0 to 1 using cell-toggle-self
3. Identify the cell directly below F (cell I)
4. Flip cell I's value from 1 to 0 (original value before any changes)
5. Leave all other cells (A, B, C, D, E, G, H) unchanged
6. Combine results into final board state: 101101000

## Cautions
- Only apply neighbor flip if the cell exists (boundary check)
- Always use original values for simultaneous updates
- This rule only applies when g1 is clicked on 0 (not when clicked on 1)
- No other cells should be modified beyond the clicked cell and its direct neighbor

Current observations and environment feedback always override this skill.