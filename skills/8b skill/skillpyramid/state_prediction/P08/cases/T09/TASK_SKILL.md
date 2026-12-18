# Predict Board State After G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph button with value 0, applying glyph-specific transition rules while respecting board boundaries.

## Possible Strategies
1. Confirm the clicked cell's glyph (g2) and value (0)
2. Apply the g2 transition rule: toggle the clicked cell itself (since no valid neighbors exist below row 3)
3. Maintain all other cells unchanged

## Retrieved Lessons
- **toggle-cell-value**: Base operation for flipping cell values (0↔1)
- **state-prediction-p08-h14**: Glyph-specific rules for g2 (toggle cell below when value is 0)
- **state-prediction-p08-h03**: Confirms g2 toggles cell value without neighbor changes in observed cases

## Execution Checklist
1. **Verify Glyph**: Confirm button G has glyph g2 (from layout: G is g2)
2. **Check Value**: Confirm G's value is 0 (from initial state: G=0)
3. **Apply Rule**: Toggle G's value (0→1) as no valid neighbors exist below row 3
4. **Preserve Others**: Leave all other cells (A-I except G) unchanged

## Cautions
- **Boundary Handling**: No cell exists below row 3, so no neighbor toggles occur
- **Rule Consistency**: Conflicting rules in retrieved skills are resolved by prioritizing explicit neighbor interaction rules
- **Simultaneous Updates**: Apply changes to all cells using the original board state

Current observations and environment feedback always override this skill.