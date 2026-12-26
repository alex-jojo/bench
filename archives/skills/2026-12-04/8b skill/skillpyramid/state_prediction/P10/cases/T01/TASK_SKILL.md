# Predict Board State After G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with value 1 in a 3x3 grid, applying glyph-specific transition rules for simultaneous state updates.

## Possible Strategies
1. Verify the clicked cell (C) has value 1 and glyph g3
2. Apply g3 transition rule for value 1: toggle the cell and left neighbor if not on the right edge
3. Calculate new board state using original values

## Retrieved Lessons
- **toggle-cell-value**: Base operation to flip cell values (0 ↔ 1)
- **state-prediction-p10-h18**: Glyph-specific rules for g3 require toggling left neighbor if not on right edge
- **state-prediction-p10-h11**: Glyph rules must be applied after base toggle operation

## Execution Checklist
1. **Confirm Clicked Cell**: Verify cell C (row 1, column 3) has value 1 and glyph g3
2. **Apply Base Toggle**: Use [toggle-cell-value] to flip cell C from 1 → 0
3. **Check Position**: Since cell C is on the right edge (column 3), no left neighbor toggling is required
4. **Apply Changes**: Update cell C to 0 while keeping all other cells unchanged
5. **Validate Output**: New board state should be 110001011

## Cautions
- Assumes rules apply to 3x3 grid with boundary clipping
- Requires original state for simultaneous updates
- No neighbor toggling occurs for g3 on right edge
- Rules for g3 when cell is 1 are not fully validated but applied based on available evidence

Current observations and environment feedback always override this skill.