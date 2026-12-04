# Predict Glyph Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 board state after clicking a cell with a specific glyph (g1, g2, or g3) and value (0 or 1), applying glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph and pre-click value
2. Apply base toggle operation (0 ↔ 1) using toggle-cell-value
3. Apply glyph-specific neighbor rules based on pre-click value
4. Apply all changes simultaneously to original board state
5. Clip changes at board boundaries

## Retrieved Lessons
- **toggle-cell-value**: Base operation for flipping a cell's value between 0 and 1
- **state-prediction-p08-h18**: For g3 cells, if pre-click value was 1, toggle cell to the right (if within bounds)
- **state-prediction-p08-h11**: Changes must be applied simultaneously to original board state with boundary clipping

## Execution Checklist
1. Confirm clicked cell is A (row 1, column 1) with glyph g3
2. Check pre-click value of A: 
   - Original board state: 110111000 → A = 1
3. Apply base toggle operation (1 → 0) to cell A
4. Since pre-click value was 1 for g3:
   - Toggle cell to the right (B) if within bounds
   - Original B value = 1 → new value = 0
5. Leave all other cells unchanged
6. Apply changes simultaneously using original board state
7. Clip at board boundaries (no changes beyond grid)

## Cautions
- Always use original board state for simultaneous updates
- Only g3 has neighbor effects when pre-click value is 1
- Boundary clipping prevents out-of-grid modifications
- No chained clicks or additional operations

Current observations and environment feedback always override this skill.