# Predict Board State After G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with value 0 in a 3x3 grid, following glyph-specific transition rules.

## Possible Strategies
1. Verify the clicked cell (C) has value 0
2. Apply g3 glyph transition rules for 0 state
3. Calculate neighbor cell modifications
4. Generate new board state using original values

## Retrieved Lessons
- **toggle-cell-value**: Base operation for flipping cell values
- **state-prediction-p10-h18**: Glyph-specific rules for g3 (toggle left neighbor and self when value is 0)
- **state-prediction-p10-h11**: Apply glyph rules after toggling

## Execution Checklist
1. Confirm clicked cell (C) is g3 and has value 0
2. Toggle cell C (0 → 1)
3. Toggle left neighbor (B) from 0 → 1
4. Keep all other cells unchanged
5. Apply changes simultaneously using original board state

## Cautions
- Ensure all changes apply simultaneously using original board values
- Clip boundary effects (no wrap-around)
- Do not trigger chained clicks
- Verify neighbor toggling rules for g3 when value is 0

Current observations and environment feedback always override this skill.