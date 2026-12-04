# Predict Board State for Instance P08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 board state after clicking a specific cell (B in this case) with a known glyph (g1) and pre-click value (0), applying glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph and pre-click value
2. Apply the toggle-cell-value operation to the clicked cell
3. Apply glyph-specific neighbor rules based on the pre-click value
4. Clip changes at board boundaries
5. Apply all changes simultaneously using the original board state

## Retrieved Lessons
- **toggle-cell-value**: Provides the foundation for inverting a cell's value (0 ↔ 1) when clicked
- **state-prediction-p08-h18**: Defines glyph-specific neighbor rules:
  - g1: If clicked cell was 0, flip cell directly below (if within bounds)
  - g1: If clicked cell was 1, flip cell directly above (if within bounds)
- **state-prediction-p08-h06**: Confirms g1's behavior with observed examples (e.g., clicking E (g1, 0) flipped E and H)

## Execution Checklist
1. **Identify clicked cell**: Button B (row 1, column 2) with glyph g1 and value 0
2. **Toggle clicked cell**: Apply [reuse skill: toggle-cell-value] to B (0 → 1)
3. **Apply g1 neighbor rule for 0**: Flip the cell directly below B (cell E at row 2, column 2)
4. **Toggle neighbor cell**: Apply [reuse skill: toggle-cell-value] to E (0 → 1)
5. **Clip at boundaries**: No out-of-bounds changes (cell E is within bounds)
6. **Maintain unchanged cells**: All other cells remain at their original values

## Cautions
- Assumes simultaneous updates using the original board state (no chained effects)
- Requires explicit glyph-specific rules not fully documented in the context
- Boundary clipping must be implemented explicitly (e.g., no cell above row 1 or below row 3)

Current observations and environment feedback always override this skill.