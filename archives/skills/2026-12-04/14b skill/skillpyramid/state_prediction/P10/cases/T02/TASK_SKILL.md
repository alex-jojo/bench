# Predict Glyph Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for a 3x3 board with glyph-specific transition rules, focusing on g3 glyphs clicked when their value is 0.

## Possible Strategies
Apply glyph-specific transition rules based on pre-click value using original board state for simultaneous updates.

## Retrieved Lessons
- toggle-cell-value: Provides base mechanism for value inversion (0 ↔ 1)
- state-prediction-p10-h16: Demonstrates g3 rule for 0-value clicks (toggle self and left neighbor)
- state-prediction-p10-h14: Shows handling of pre-click value checks for glyph-specific rules

## Execution Checklist
1. **Identify clicked cell**: Button C (row 1, column 3) with glyph g3
2. **Check pre-click value**: 0 (given in task instruction)
3. **Apply g3 rule for 0**: 
   - Toggle C (column 3) from 0 → 1
   - Toggle left neighbor B (column 2) from 0 → 1
   - Boundary check: B exists (column 2) so both cells are updated
4. **Maintain other cells**: A, D-I remain unchanged
5. **Clip at boundaries**: No out-of-bounds cells affected
6. **Simultaneous update**: Use original board state (100101001) as reference

## Cautions
- Assumes g3 rules from observed trajectories (toggle self and left neighbor on 0)
- No evidence for g3 behavior on 1 or other glyphs in this scenario
- Changes must be applied to original board state, not intermediate results

Current observations and environment feedback always override this skill.