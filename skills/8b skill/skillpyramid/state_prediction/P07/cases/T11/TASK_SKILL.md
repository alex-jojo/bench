# Predict Board State After G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with a known pre-click value of 0, following glyph-specific transition rules.

## Possible Strategies
1. Confirm the clicked cell (E) is g3 glyph and pre-click value 0
2. Toggle cell state from 0 to 1 using toggle-cell-state
3. Apply g3 transition rules to affected cells using original board state
4. Calculate new board state with simultaneous updates

## Retrieved Lessons
- **toggle-cell-state**: Inverts clicked cell's state (0 ↔ 1) without affecting neighbors
- **state-prediction-p07-h08**: For g3 glyphs, if value was 0, toggle left neighbor; if 1, no neighbor changes
- **state-prediction-p07-h06**: Glyph-specific rules apply to all g3 cells, with boundary clipping

## Execution Checklist
- **Verify Glyph**: Confirm cell E has glyph g3
- **Check Value**: Confirm pre-click value is 0
- **Toggle Cell**: Apply toggle-cell-state to E (0 → 1)
- **Toggle Neighbor**: Since original value was 0, toggle left neighbor D (0 → 1)
- **Final State**: All changes apply to original board state simultaneously

## Cautions
- Ensure all changes apply to original board state (not updated state)
- Avoid chained clicks by processing all updates simultaneously
- Differentiate between glyph identity and pre-click value effects
- Clip at board boundaries (no left neighbor for D, but D is valid)

Current observations and environment feedback always override this skill.