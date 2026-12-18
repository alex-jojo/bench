# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with a specific glyph, applying glyph-specific transition rules and neighbor effects.

## Possible Strategies
1. Identify the clicked cell's glyph and value
2. Determine the neighbor stencil pattern based on glyph rules
3. Calculate neighbor updates using (clicked, neighbor) value pairs
4. Apply all changes simultaneously using the original board state

## Retrieved Lessons
- **toggle-clicked-cell**: Base operation for flipping the clicked cell's value
- **state-prediction-p11-h16**: Glyph-specific rules for g1/g3 (no neighbor interactions for g1)
- **state-prediction-p11-h20**: Conditional neighbor flips based on glyph and clicked value

## Execution Checklist
1. **Identify Clicked Cell**: Button F (row 2, column 3) with glyph g1 and original value 1
2. **Apply Base Toggle**: Flip clicked cell (F) from 1 to 0
3. **Check Glyph Rules**: For g1, only toggle clicked cell (no neighbor interactions)
4. **Apply Changes**: Update board state using original values
5. **Verify**: Ensure only clicked cell changed, neighbors remain unchanged

## Cautions
- Assumes glyph-specific rules are correctly applied
- Requires exact (clicked, neighbor) value mapping for neighbor updates
- No neighbor interactions for g1 based on retrieved skill state-prediction-p11-h16

Current observations and environment feedback always override this skill.