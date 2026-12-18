# Predict Board State After G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state changes when clicking a g3 glyph button with a known pre-click value of 1.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and value (1)
2. Apply the glyph-specific transition rule for g3 when value is 1
3. Calculate the new state using the original board values

## Retrieved Lessons
- For g3 glyphs, clicking a cell with value 1 toggles the cell itself without affecting neighbors (as seen in the example where clicking A (g3) with value 1 resulted in A changing to 0 while B and D remained unchanged)
- All changes must be applied simultaneously using the original board state
- Neighbors are only affected if specified by the glyph's transition rule

## Execution Checklist
1. Confirm the clicked cell is A (g3) with pre-click value 1
2. Toggle the clicked cell's value (1 → 0)
3. Leave all neighboring cells unchanged
4. Apply the change simultaneously to the original board state

## Cautions
- The rule for g3 glyphs depends on the original value (0 or 1)
- Neighbors are only updated if explicitly specified by the glyph's transition rule
- Always use the original board state for calculations

Current observations and environment feedback always override this skill.