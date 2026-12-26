# Glyph State Conditional Toggle for Instance P02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict board state transitions for Instance P02 using glyph-specific rules with conditional neighbor effects based on pre-click cell values (0/1).

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and pre-click value (1)
2. Apply glyph-specific toggle rules using the original board state
3. Clip changes at board boundaries and apply all changes simultaneously

## Retrieved Lessons
- **glyph-state-conditional-toggle**: Provides foundation for glyph-value conditional neighbor toggles. For g3, if original value was 1, toggle cell to the right (if in bounds).
- **state-prediction-p02-h06**: Demonstrates P02-specific glyph toggle application. For g3, toggling a 1 affects the cell to the right.
- **state-prediction-p02-h15**: Shows reuse of glyph state transition patterns. g3 toggles itself and may affect right neighbor when original value is 1.

## Execution Checklist
1. Confirm clicked cell I (row 3, column 3) has glyph g3 and value 1
2. Toggle clicked cell I from 1 → 0
3. Check if cell to the right of I exists (column 4, which is out of bounds)
4. Apply boundary clipping: no change to non-existent cell
5. Preserve all other cells unchanged
6. Generate new board state string using original values

## Cautions
- Assumes no chained clicks or additional effects beyond specified rules
- Requires explicit knowledge of glyph-specific patterns not provided in context
- Boundary clipping prevents out-of-bounds operations

Current observations and environment feedback always override this skill.