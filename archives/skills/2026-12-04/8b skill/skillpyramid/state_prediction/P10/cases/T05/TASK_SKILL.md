# Predict Board State After G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph cell with a known pre-click value (0 or 1), applying glyph-specific transition rules while respecting board boundaries.

## Possible Strategies
1. Confirm the clicked cell's pre-click value (0/1) from the board state
2. Identify the glyph type (g2) and its transition rules
3. Calculate neighbor cell modifications according to rules
4. Apply changes to all cells simultaneously using the original board state

## Retrieved Lessons
- **toggle-cell-value**: Base value flipping operation for all glyphs
- **state-prediction-p10-h18**: Glyph-specific rules for g2 (toggle cell and right neighbor if not on right edge)
- **state-prediction-p10-h11**: Glyph rule application with value dependency
- **state-prediction-p10-h09**: Neighbor interaction rules for g2 (no evidence of toggling in trajectory)

## Execution Checklist
1. **Verify Pre-Click Value**: Confirm clicked cell (G) has value 0 from "000110011" board state
2. **Identify Glyph**: Confirm glyph is g2 (button G, row 3, column 1)
3. **Determine Position**: 
   - Column 1 (left edge) → apply g2 rule: toggle only clicked cell
   - Right neighbor (cell H) is column 2, but left-edge rule prevents neighbor toggling
4. **Apply Changes**:
   - Toggle cell G (0 → 1)
   - Leave all other cells unchanged
5. **Validate**: New board state should be "000110111" (only G changes from 0 to 1)

## Cautions
- Same glyph may have different effects based on pre-click value (0 vs 1)
- Neighbor interactions require boundary clipping (no wrap-around)
- All changes must use original board state for simultaneous updates
- Unresolved cases: Rules for g2 when cell is 0 (neighbor toggling) not fully validated

Current observations and environment feedback always override this skill.