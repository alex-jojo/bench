# Predict Board State for Instance P11

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 board state after a click operation on a specific cell, applying glyph-specific transition rules with simultaneous updates.

## Possible Strategies
1. Identify the clicked cell's glyph and value from the initial observation
2. Apply the glyph-specific rule for the original value (0 or 1)
3. Use the cell-toggle-self operation for the clicked cell
4. Apply neighbor modifications as per glyph rules
5. Ensure all changes are computed simultaneously using original values

## Retrieved Lessons
- **cell-toggle-self**: Provides atomic operation to flip a cell's value (0↔1) independently
- **state-prediction-p11-h04**: Defines glyph-specific rules for g1, g2, g3 with neighbor interactions
- **state-prediction-p11-h08**: Confirms g1's behavior when clicked on 0 includes flipping the cell below

## Execution Checklist
1. Verify the clicked cell (B) has glyph g1 and original value 0
2. Apply cell-toggle-self to flip B from 0→1
3. Identify the cell directly below B (cell E at position 5)
4. Flip cell E from 0→1 using original values
5. Leave all other cells unchanged
6. Combine results into new board state string

## Cautions
- Always use original board values for simultaneous updates
- Boundary clipping prevents out-of-bounds modifications
- Do not assume rules for untested cases (e.g., g1 on 1)
- Neighbor modifications depend on original clicked value

Current observations and environment feedback always override this skill.