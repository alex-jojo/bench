# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g1, considering its value and transition rules.

## Possible Strategies
1. Verify the clicked cell's value (0/1) before transition
2. Identify glyph-specific transition rules for g1
3. Apply simultaneous state updates using original board configuration
4. Ensure boundary clipping and no chained clicks

## Retrieved Lessons
- **toggle-cell-value**: Invert clicked cell's value (0 ↔ 1)
- **state-prediction-p08-h15**: For g1, toggle adjacent cells only if original value was 1
- **state-prediction-p08-h08**: For g1 with value 0, only toggle the clicked cell

## Execution Checklist
1. Confirm clicked cell E (position 5) has value 0 and glyph g1
2. Since value is 0 and glyph is g1:
   - Toggle cell E to 1
   - Do not modify neighboring cells (per g1 rules)
3. Apply changes simultaneously using original board state
4. Clip at board boundaries (no effect here)
5. Ensure no chained clicks

## Cautions
- Transition rules vary for same glyphs based on initial value
- All changes must use original board state
- No chained clicks or sequential updates
- Verify boundary behavior for edge cells

Current observations and environment feedback always override this skill.