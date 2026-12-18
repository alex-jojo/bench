# Predict Board State After G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph button with a pre-click value of 1, following glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and pre-click value (1)
2. Apply the g2 transition rule for clicked=1 using the original board state
3. Calculate cell updates while respecting board boundaries
4. Apply changes simultaneously to all affected cells

## Retrieved Lessons
- **toggle-cell-value**: Flips the clicked cell's value (0↔1) without affecting neighbors
- **state-prediction-p08-h14**: For g2, if original value was 0, toggle the cell directly below
- **state-prediction-p08-h16**: Clicking a g2 cell toggles its value, with neighbor interactions dependent on original value

## Execution Checklist
1. **Verify Clicked Cell**: Confirm button D (row 2, column 1) has glyph g2 and pre-click value 1
2. **Apply Core Toggle**: Use toggle-cell-value to flip D from 1 to 0
3. **Check Neighbor Rules**: Since original value was 1, no neighbor toggles are applied (per state-prediction-p08-h14)
4. **Apply Changes**: Update D to 0 while keeping all other cells unchanged
5. **Validate Boundaries**: Ensure no out-of-bound neighbor modifications

## Cautions
- **Boundary Handling**: No changes to out-of-bound neighbors (e.g., no cell below row 3)
- **No Chained Effects**: Only the clicked cell is modified
- **Rule Consistency**: Follows state-prediction-p08-h14 for g2 rules when original value is 1

Current observations and environment feedback always override this skill.