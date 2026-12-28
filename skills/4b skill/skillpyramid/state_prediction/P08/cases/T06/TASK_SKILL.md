# Predict Glyph Click State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific glyph (g1/g2/g3) on a 3x3 grid, applying transition rules based on the clicked cell's value and glyph.

## Possible Strategies
1. Identify the clicked cell's glyph (g1/g2/g3) and its current value (0 or 1).
2. Apply the transition rule for the glyph: flip the clicked cell's value (0→1 or 1→0).
3. Leave all other cells unchanged, including neighbors (clipped at boundaries).

## Retrieved Lessons
- **Glyph-specific rules**: All glyphs (g1, g2, g3) flip the clicked cell's value without affecting neighbors (state-prediction-p08-h17).
- **Atomic flip operation**: Clicking a cell with glyph g1/g2/g3 flips its value independently (cell-flip-atomic).
- **No neighbor effects**: No evidence of stencil-based neighbor rules (e.g., up_right_down) in the recorded steps (state-prediction-p08-h17).

## Execution Checklist
1. **Identify the clicked cell**: Button B (row 1, column 2) has glyph g1.
2. **Check the clicked cell's value**: Before click, B = 0.
3. **Apply the flip rule**: Flip B from 0 → 1.
4. **Leave all other cells unchanged**: A, C, D, E, F, G, H, I remain the same.

## Cautions
- Assumes the transition rules for glyph g1 when clicked is 0 are correctly applied.
- No neighbor changes occur, as per the observed behavior in the benchmark.
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.