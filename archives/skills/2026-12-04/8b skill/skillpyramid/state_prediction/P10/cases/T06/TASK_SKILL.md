# Predict Board State After G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with a known pre-click value of 1, applying glyph-specific transition rules and simultaneous updates.

## Possible Strategies
1. Verify the clicked cell (I) has pre-click value 1
2. Apply g3 glyph transition rules for value 1
3. Calculate neighbor cell modifications per rules
4. Generate post-click board state with simultaneous updates

## Retrieved Lessons
- **toggle-cell-value**: Base value flipping mechanism (0 ↔ 1)
- **state-prediction-p10-h18**: Glyph-specific rule application for g3
- **state-prediction-p10-h11**: Value-dependent neighbor interactions

## Execution Checklist
1. **Verify Pre-Click Value**: Confirm cell I (position 3,3) is 1 in the original board state "000011011"
2. **Apply G3 Rule**: Since cell I is on the right edge (column 3), toggle only the clicked cell
3. **Simultaneous Update**: Change cell I from 1 to 0 while keeping other cells unchanged
4. **Boundary Check**: Ensure no wrap-around effects (no left neighbor to toggle)

## Cautions
- Assumes rules are applied to original board state
- No chained clicks occur
- Boundary clipping is enforced (no left neighbor toggling for rightmost column)
- Rules for g3 when cell is 0 are not validated in this trajectory

Current observations and environment feedback always override this skill.