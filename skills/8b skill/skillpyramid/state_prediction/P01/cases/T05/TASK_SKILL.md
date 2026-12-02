# Predict Board State After G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 1, applying glyph-specific transition rules for simultaneous updates.

## Possible Strategies
1. Confirm the clicked cell (G) is g2 with value 1
2. Identify adjacent cells (D, E, H) based on board position
3. Apply g2 transition rules for value 1: toggle itself and the cell to the right
4. Compute new board state using original values

## Retrieved Lessons
- **cell-toggle-rule**: Base mechanism for toggling cell values (0 ↔ 1)
- **state-prediction-p01-h04**: For g2 cells, value 1 triggers self and right neighbor toggles
- **state-prediction-p01-h03**: Neighbor interaction patterns for glyphs

## Execution Checklist
1. **Verify Glyph**: Confirm cell G has glyph g2 (from initial observation)
2. **Check Value**: Confirm cell G is 1 (from initial observation)
3. **Identify Neighbors**: 
   - Cell to the right of G is H (column 2)
4. **Apply Rules**:
   - Toggle cell G (1 → 0)
   - Toggle cell H (0 → 1)
5. **Simultaneous Update**: Apply changes using original board state (101110101)

## Cautions
- Assumes no additional neighbor effects beyond specified rules
- Requires exact neighbor cell identification based on board position
- Boundary handling: Rightmost column cells (like H) have no cell to the right

Current observations and environment feedback always override this skill.