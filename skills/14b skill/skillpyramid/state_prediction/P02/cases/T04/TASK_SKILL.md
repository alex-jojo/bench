# Predict Board State After Clicking g1 (Button F)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell (button F) with value 1 on a 3x3 grid using glyph-specific transition rules.

## Possible Strategies
Apply the transition rule for glyph g1: when a g1 cell is clicked with value 1, flip the clicked cell and its down neighbor (if in bounds). Use the original board state to compute simultaneous updates.

## Retrieved Lessons
- **state-prediction-p02-h03** provides explicit rules for g1: flipping self and down neighbor when value is 1.
- **state-prediction-p02-h01** and **state-prediction-p02-h12** confirm boundary clipping and simultaneous updates.
- **state-prediction-p02-h10** validates that g1 affects only self and down neighbor in observed cases.

## Execution Checklist
1. **Identify clicked cell**: Button F (row 2, column 3) with glyph g1.
2. **Check original value**: The clicked cell (F) has value 1.
3. **Apply g1 rule**:
   - Flip the clicked cell (F).
   - Flip the down neighbor (I, row 3, column 3) if in bounds.
4. **Clip at boundaries**: I is in bounds (row 3, column 3), so it is flipped.
5. **Compute new board state**:
   - Original board: `110101011` (A=1, B=1, C=0, D=1, E=0, F=1, G=0, H=1, I=1).
   - After flipping F (1→0) and I (1→0): `110100010`.

## Cautions
- Rules for g1 may vary based on position (e.g., edge vs. center cells). This solution assumes the rule from state-prediction-p02-h03 applies.
- No neighbor updates for g1 when value is 0 (untested scenario).
- Ensure all changes are applied simultaneously using original values before any updates.

Current observations and environment feedback always override this skill.