# Predict Board State After g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with a known pre-click value of 1, applying glyph-specific transition rules while maintaining simultaneous updates and boundary constraints.

## Possible Strategies
1. Confirm clicked cell (C) has glyph g3 and pre-click value 1
2. Apply g3 transition rule for 1-state: toggle self and adjacent cells
3. Maintain original board state for unchanged cells
4. Clip boundary interactions and prevent chained clicks

## Retrieved Lessons
- **g3 Rule**: When clicked with value 1, toggle self and left neighbor (confirmed by state-prediction-p01-h03 and state-prediction-p01-h04)
- **Boundary Handling**: Rightmost column cells (like C) have no cell to the right, but left neighbor (B) exists
- **Simultaneous Updates**: All changes must use the original board state (from cell-toggle-rule)

## Execution Checklist
1. **Verify Glyph**: Confirm clicked cell (C) has glyph g3
2. **Check Value**: Confirm pre-click value is 1 (as given in task instruction)
3. **Apply Rule**: 
   - Toggle cell C (value 1 → 0)
   - Toggle left neighbor B (value 1 → 0)
4. **Preserve Others**: All cells except C and B remain unchanged
5. **Boundary Check**: No further neighbors to modify (C is column 3)

## Cautions
- **Boundary Limitation**: Rightmost column cells only affect existing neighbors
- **State Independence**: Rule applies specifically to g3 with value 1
- **No Chained Effects**: Only the specified cells change; no subsequent interactions occur

Current observations and environment feedback always override this skill.