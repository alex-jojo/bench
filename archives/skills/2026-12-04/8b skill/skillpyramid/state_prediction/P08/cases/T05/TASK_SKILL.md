# Predict Board State After G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with a known pre-click value of 1, following glyph-specific transition rules.

## Possible Strategies
1. Confirm the clicked cell's glyph (g3) and pre-click value (1)
2. Apply g3 transition rule for value=1:
   - Toggle the clicked cell's value (1 → 0)
   - Toggle adjacent cells (up, down, left, right) using original board state
3. Compute simultaneous state updates across all cells

## Retrieved Lessons
- Use base toggle operation for value inversion (toggle-cell-value)
- Apply glyph-specific neighbor toggling for g3 when value=1 (state-prediction-p08-h15)
- Ensure all changes are applied simultaneously using original board state (state-prediction-p08-h02)

## Execution Checklist
- Verify clicked cell is g3 glyph (button H in this case)
- Confirm pre-click value is 1 (as given in observation)
- Toggle clicked cell value: 1 → 0
- Toggle adjacent cells (G, I, E) using original values:
  - G (0 → 1)
  - I (1 → 0)
  - E (0 → 1)
- Keep all other cells unchanged
- Apply changes simultaneously using original board state (111000011)
- Output final board state: 111010100

## Cautions
- Assumes rules apply to all g3 cells
- Requires exact pre-click value verification (value must be 1)
- Neighbors are only toggled when original value was 1
- Changes are applied simultaneously using original state, not updated values

Current observations and environment feedback always override this skill.