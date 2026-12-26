# Predict Board State for Instance P10

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 board state after clicking a specific cell with a given glyph and original value, following glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's position, glyph, and original value
2. Apply the glyph-specific transition rule from retrieved skills
3. Compute new values using original board state (no chained effects)

## Retrieved Lessons
- **toggle-clicked-cell-value**: Provides base operation for flipping a cell's value (0 ↔ 1) without affecting neighbors
- **state-prediction-p10-h05**: Confirms g1 rules: clicking any g1 cell toggles only the clicked cell (no neighbor effects)
- **state-prediction-p10-h12**: Confirms g1/g2/g3 rules: g1 and g2 only toggle self, g3 toggles self and left neighbor if original value was 0

## Execution Checklist
1. Confirm clicked cell is B (row 1, column 2) with value 1
2. Identify glyph g1 for cell B
3. Apply g1 rule: Toggle only the clicked cell (no neighbor effects)
4. Construct new board state with updated value for B

## Cautions
- Only g3 has conditional neighbor effects (depends on original value)
- g1 and g2 rules are unambiguous: only self-toggle
- Always use original board state for calculations (no chained clicks)
- No intermediate rewards - only terminal reward for exact match

Current observations and environment feedback always override this skill.