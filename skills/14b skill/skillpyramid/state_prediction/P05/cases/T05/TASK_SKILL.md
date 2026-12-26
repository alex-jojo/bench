# Predict Next Board State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State-transition prediction for a 3x3 grid with glyphs g1, g2, g3 following specific rules.

## Possible Strategies
Apply glyph-specific transition rules using original board state values, flipping the clicked cell and relevant neighbors as defined by the glyph's rule.

## Retrieved Lessons
- **state-prediction-p05-h13**: Confirms g1 flips down neighbor when clicked on 1, but here we're dealing with g1 clicked on 0.
- **state-prediction-p05-h06**: Directly states g1 clicked on 0 flips the cell and its down neighbor.
- **state-prediction-p05-h07**: Confirms g1 clicked on 0 flips the cell and down neighbor (consistent with h06).
- **state-prediction-p05-h17**: Notes g1 clicked on 0 flips self and down neighbor (with some ambiguity about left neighbor in other cases).

## Execution Checklist
1. Identify the clicked cell (B) and its glyph (g1) from the layout.
2. Check the original value of the clicked cell (B = 0).
3. Apply the rule for g1 when clicked on 0: flip the clicked cell and its down neighbor (E).
4. Use original values for all updates (do not use intermediate results).
5. Clip at boundaries (no neighbor below row 3).
6. Leave all other cells unchanged.

## Cautions
- Conflicting rules for g1 when clicked on 1 (not applicable here).
- Ensure down neighbor (E) is within bounds (row 2, column 2 exists).
- Do not trigger chained clicks or apply rules to cells modified by this click.

Current observations and environment feedback always override this skill.