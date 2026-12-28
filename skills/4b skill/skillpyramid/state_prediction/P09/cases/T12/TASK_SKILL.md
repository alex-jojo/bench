# State Prediction for P09 with Glyph g1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking glyph g1 at cell E (row 2, column 2) with initial state 001011110.

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and value (1)
2. Apply glyph-specific rules for g1 and value 1
3. Determine affected neighbors using stencil rules
4. Update neighbors based on neighbor_table_00_01_10_11
5. Flip the clicked cell's value

## Retrieved Lessons
- Use cell-flip-base for core toggling
- Apply glyph-specific neighbor modifications
- Use neighbor_table_00_01_10_11 for neighbor updates
- Clip at boundaries and preserve every other cell

## Execution Checklist
1. Confirm clicked cell is E (row 2, column 2)
2. Check initial state: 001011110
3. Identify glyph: g1
4. Confirm clicked value: 1
5. Apply glyph g1 rules for value 1
6. Determine affected neighbors (right and down)
7. For each neighbor:
   a. Get original value
   b. Apply neighbor_table_00_01_10_11 with (clicked=1, neighbor=original)
8. Flip clicked cell from 1→0
9. Apply all changes simultaneously

## Cautions
- Ensure stencil rules are applied correctly for g1
- Verify neighbor_table entries are used properly
- Clip at board boundaries
- Preserve every other cell as per rules
- No chained clicks