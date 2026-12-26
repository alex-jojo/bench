# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g1 and value 1, applying glyph-specific transition rules and neighbor toggling.

## Possible Strategies
1. Verify clicked cell's value (1) and glyph (g1)
2. Toggle the clicked cell's value (1 → 0)
3. Toggle adjacent cells (up, down, left, right) based on original board state
4. Apply all changes simultaneously using the original board state

## Retrieved Lessons
- **toggle-cell-value**: Base operation for inverting cell values
- **state-prediction-p08-h15**: Glyph-specific rules for g1/g2/g3 with value-dependent neighbor toggling
- **state-prediction-p08-h08**: Glyph-specific toggle logic with boundary handling

## Execution Checklist
1. **Verify Clicked Cell**: Confirm cell E (row 2, column 2) has value 1 and glyph g1
2. **Apply Base Toggle**: Invert cell E from 1 → 0 using toggle-cell-value
3. **Toggle Neighbors**: 
   - Cell B (row 1, column 2): 0 → 1
   - Cell D (row 2, column 1): 0 → 1
   - Cell F (row 2, column 3): 1 → 0
   - Cell H (row 3, column 2): 0 → 1
4. **Simultaneous Update**: Apply all changes using the original board state (101011101)
5. **Validate Output**: New state should be 111100111

## Cautions
- Ensure all changes use the original board state, not intermediate values
- Only toggle adjacent cells when original value was 1
- Maintain boundary clipping for edge cells (none apply here)
- No chained clicks or additional effects

Current observations and environment feedback always override this skill.