# Predict Board State for Instance P11

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 board state after a single click operation on a glyph-based cell, following glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph and original value
2. Apply the glyph-specific rule for the original value (0 or 1)
3. Toggle the clicked cell using the shared cell-toggle-self operation
4. Apply neighbor effects if specified by the glyph's rule
5. Clip changes at board boundaries and apply updates simultaneously

## Retrieved Lessons
- **cell-toggle-self**: Provides base logic for toggling the clicked cell's value (0↔1)
- **state-prediction-p11-h04**: Establishes that g3 clicked on 1 only toggles self
- **state-prediction-p11-h17**: Confirms neighbor interactions depend on original value

## Execution Checklist
1. Confirm the clicked cell (A) has glyph g3 and original value 1
2. [reuse skill: cell-toggle-self] to flip A's value from 1→0
3. Verify g3 rules: when clicked on 1, no neighbor interactions occur
4. Leave all other cells unchanged
5. Output the new board state as a 9-character string in A-I order

## Cautions
- Only apply neighbor effects when the original value was 0 (not 1)
- Always use original board state for simultaneous updates
- Do not assume rules for untested cases (e.g., g3 on 0)
- Boundary checks required for neighbor interactions

Current observations and environment feedback always override this skill.