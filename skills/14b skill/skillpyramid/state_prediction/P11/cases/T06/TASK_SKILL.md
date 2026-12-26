# Predict Board State for Instance P11

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for toggle-based cellular automata in instance P11 with glyph-specific rules

## Possible Strategies
1. Identify the clicked cell's glyph and original value
2. Apply glyph-specific transition rules using the cell-toggle-self operation
3. Handle neighbor interactions based on original value and glyph type
4. Apply all changes simultaneously using original board state

## Retrieved Lessons
- cell-toggle-self provides the base mechanism for cell value inversion
- state-prediction-p11-h04 contains shared toggle operations for glyphs
- state-prediction-p11-h11 describes atomic toggle reuse patterns
- For g2, only tested rules exist for value 1 (self-toggle only)
- Neighbor interactions are glyph-specific and depend on original value

## Execution Checklist
1. Identify clicked cell C (position 3) with value 0 and glyph g2
2. Apply [reuse skill: cell-toggle-self | when: clicked cell is 0 | provides: toggle self] to flip C from 0→1
3. Check if g2 has defined neighbor interactions for value 0 (no evidence found)
4. Apply all changes simultaneously using original board state
5. Clip at board boundaries (no out-of-bounds updates)
6. Leave all other cells unchanged

## Cautions
- No tested rules exist for g2 clicked on 0 - assuming only self-toggle
- Must apply all changes simultaneously using original values
- Neighbor interactions are glyph-specific and must be explicitly defined
- Do not assume untested behavior patterns for unknown glyph-state combinations

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: cell-toggle-self | when: the workflow needs cell-toggle-self | provides: Toggle the clicked cell's value (0↔1) independently of neighbors]