# Predict Board State for Instance P12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell in instance P12, applying glyph-specific transition rules with simultaneous updates

## Possible Strategies
Apply glyph-specific rules to clicked cell and neighbors based on pre-click value, using simultaneous updates. For g1, toggle clicked cell and flip cell below if exists.

## Retrieved Lessons
- **cell-toggle**: Provides base mechanism for inverting cell values (0 ↔ 1)
- **state-prediction-p12-h11**: Defines glyph-specific rules including g1's effect on cell below when value is 1
- **state-prediction-p12-h12**: Confirms g1's value-dependent neighbor toggling (cell below) and g2/g3 self-only toggling

## Execution Checklist
1. Confirm clicked cell (F) has glyph g1 and pre-click value 1
2. Toggle clicked cell (F) using [cell-toggle] operation (1 → 0)
3. Flip cell below (I) if it exists (row+1, same column)
4. Apply all changes simultaneously using original board state
5. Clip changes at board boundaries (no out-of-bounds modifications)
6. Maintain all other cells unchanged

## Cautions
- Only applies to single click with known pre-click value
- Does not account for chained reactions or multiple clicks
- Assumes accurate detection of pre-click value and glyph type
- g1's rule for value 0 remains unobserved and unresolved

Current observations and environment feedback always override this skill.