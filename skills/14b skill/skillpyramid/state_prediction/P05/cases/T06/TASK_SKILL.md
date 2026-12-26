# Predict Next Board State for P05

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State-transition prediction for a 3x3 grid with glyphs g1, g2, and g3 based on observed rules.

## Possible Strategies
Apply glyph-specific rules to the clicked cell and its neighbors using original board values, then compute simultaneous updates. For g3, flip the clicked cell and its right neighbor when clicked on 1.

## Retrieved Lessons
- **g2-self-toggle-and-g3-right-flip**: For g3, when clicked on 1, flip the clicked cell and the right neighbor.
- **state-prediction-p05-h13**: Confirmed that clicking g3 on 1 flips the clicked cell itself, with neighbor rules inferred from merged atomic operations.

## Execution Checklist
1. Identify the clicked cell (D) and its glyph (g3).
2. Check the original value of the clicked cell (1).
3. Apply the rule for g3: flip the clicked cell and its right neighbor.
4. Use original board values to compute neighbor updates simultaneously.
5. Clip at board boundaries (no effect for edge cells).

## Cautions
- Conflicting rules exist for g3 (some suggest flipping right of right neighbor, others only right neighbor). Use the most consistent rule from merged atomic operations.
- Ensure updates are applied simultaneously using original values, not intermediate states.
- Boundary checks are critical: no neighbor to the right of column 3.

Current observations and environment feedback always override this skill.