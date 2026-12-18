# Predict Board State for P10

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph-specific button using transition rules based on the clicked cell's value and glyph type.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and position (I)
2. Determine the clicked cell's pre-click value (1)
3. Apply glyph-specific transition rules using the original board state
4. Calculate neighbor updates based on (clicked, neighbor) value pairs

## Retrieved Lessons
- Use the toggle-clicked-cell skill to invert the clicked cell's value
- Apply glyph-specific neighbor rules based on the original board state
- Clip out-of-bounds neighbor accesses and ignore non-existent neighbors

## Execution Checklist
- Confirm the clicked cell's glyph is g3
- Verify the clicked cell's pre-click value is 1
- Apply the transition rule for g3: toggle the clicked cell and flip neighbors H and F
- Calculate new values using original board state:
  - Clicked cell (I): 1 → 0
  - Neighbor H (1): 1 → 0
  - Neighbor F (1): 1 → 0
- Ensure all updates use the original board state
- Clip out-of-bounds accesses (no additional changes)

## Cautions
- Do not trigger chained updates or neighbor-dependent rules
- Ensure all calculations use the original board state
- Handle boundary cells by ignoring non-existent neighbors
- Verify the final state matches the expected format (ABCDEFGHI)

Current observations and environment feedback always override this skill.