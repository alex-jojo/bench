# Predict Board State After G3 Click (Value 1)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 cell with value 1 by applying glyph-specific transition rules to the clicked cell and its neighbors.

## Possible Strategies
1. Confirm the clicked cell (E) has glyph g3 and value 1
2. Apply transition rules for g3 when clicked as 1:
   - Toggle the clicked cell itself
   - Toggle the left neighbor (D)
3. Apply changes simultaneously using the original board state

## Retrieved Lessons
- **state-prediction-p07-h10**: For g3 cells, clicking a value 1 toggles the cell itself and the left neighbor
- **state-prediction-p07-basic-flip**: Provides atomic cell flipping for g1/g2, but g3 follows specific rules
- **state-prediction-p07-h19**: Validates that g3 rules require explicit value checks before applying neighbor interactions

## Execution Checklist
- **Verify Glyph**: Confirm button E has glyph g3
- **Check Value**: Confirm clicked cell value is 1 (original state: 1)
- **Apply Rule**: 
  - Toggle cell E (1 → 0)
  - Toggle left neighbor D (0 → 1)
- **Preserve Others**: Keep all other cells unchanged
- **Simultaneous Update**: Apply changes using original board state (before click: 110011100)

## Cautions
- Assumes neighbor_table_00_01_10_11 entries for g3 when clicked as 1
- Requires exact rule table for precise calculation
- No boundary effects for g3 (left neighbor D is within bounds)
- Changes are applied simultaneously using pre-click values

Current observations and environment feedback always override this skill.