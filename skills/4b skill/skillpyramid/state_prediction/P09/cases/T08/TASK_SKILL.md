# Predict G3 Click Board State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with value 1, applying glyph-specific rules for state transitions.

## Possible Strategies
1. Identify the clicked cell (H) and confirm its glyph (g3) and value (1).
2. Apply the g3 transition rule: flip the clicked cell's value (1→0) with no neighbor modifications.
3. Update the board state using the original values before the click.

## Retrieved Lessons
- **cell-flip-base**: Flips the clicked cell's value (0→1 or 1→0) with no neighbor modifications.
- **state-prediction-p09-h03**: Applies glyph-specific rules for g3, which involve no neighbor modifications.
- **state-prediction-p09-h02**: Handles neighbor modifications for g1, but not applicable for g3.

## Execution Checklist
1. Confirm the clicked cell is H (row 3, column 2) with value 1.
2. Apply the g3 transition rule: flip H from 1 to 0.
3. No neighbor modifications are applied for g3.
4. Update the board state using the original values before the click.

## Cautions
- Ensure stencil boundaries are respected (H is in the middle, so neighbors are G and I).
- Verify neighbor_table application for (clicked=1, neighbor=original) pairs.
- No out-of-bounds neighbors exist for H (G and I are valid).
- Current observations and environment feedback always override this skill.