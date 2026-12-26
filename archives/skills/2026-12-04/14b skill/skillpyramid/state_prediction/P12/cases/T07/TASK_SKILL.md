# Predict Glyph Transition for Instance P12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell with a known glyph type and value in Instance P12

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors based on pre-defined patterns, using original board state for simultaneous updates

## Retrieved Lessons
- **cell-toggle**: Fundamental operation to invert a cell's value (0 ↔ 1) when clicked
- **state-prediction-p12-h12**: Confirmed that g2 cells with value 0 only toggle themselves, while g2 cells with value 1 also toggle the cell above and to the left
- **state-prediction-p12-h11**: General framework for applying glyph-specific rules with simultaneous updates using original board state

## Execution Checklist
1. Confirm the clicked cell's position (D = row 2, column 1) and glyph type (g2)
2. Verify the clicked cell's value before the click (0 as given)
3. Apply the g2 transition rule for value 0: 
   - Use [reuse skill: cell-toggle] to invert the clicked cell's value (0 → 1)
   - Do not modify any neighboring cells
4. Ensure all changes are applied simultaneously using the original board state
5. Clip changes at board boundaries (no out-of-bounds modifications)
6. Generate the final board state with updated values

## Cautions
- Transition rules vary by glyph type and cell value; ensure correct rule application
- Always use the original board state for simultaneous updates
- Do not assume neighbor modifications unless explicitly defined by the glyph's rule
- Boundary conditions must be respected (no wrap-around)

Current observations and environment feedback always override this skill.