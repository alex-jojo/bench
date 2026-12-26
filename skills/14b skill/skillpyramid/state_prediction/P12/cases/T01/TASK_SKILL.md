# Predict Board State for P12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 board state after clicking a specific cell with known glyph and pre-click value, applying glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph and pre-click value
2. Apply universal cell-value-flip to toggle the clicked cell
3. Apply glyph-specific neighbor rules based on pre-click value
4. Clip changes at board boundaries and apply updates simultaneously

## Retrieved Lessons
- **cell-value-flip**: Provides atomic toggle operation for the clicked cell (0↔1)
- **state-prediction-p12-h06**: Implements rules for g2: when clicked on 1, flip the clicked cell and its down neighbor
- **state-prediction-p12-h09**: Confirms g2 has no observed rules for 1-value clicks, but h06 provides actionable rule

## Execution Checklist
1. Confirm clicked cell is D (row 2, column 1) with glyph g2 and pre-click value 1
2. Apply [reuse skill: cell-value-flip] to toggle D from 1 → 0
3. Apply g2-specific rule for value 1: flip down neighbor (G at row 3, column 1)
   - Original G value is 0 → becomes 1
4. Clip changes at boundaries (no other neighbors affected)
5. Generate new board state with simultaneous updates using original values

## Cautions
- Only applies to single click with known pre-click value
- Assumes no chained reactions or additional rule tables
- g2 rules for 1-value clicks are inferred from h06 and may not match actual rules
- Boundary clipping prevents out-of-bounds neighbor changes

Current observations and environment feedback always override this skill.