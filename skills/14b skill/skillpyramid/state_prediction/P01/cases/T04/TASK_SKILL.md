# Predict Next Board State for g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final board state after clicking a g1 cell in a 3x3 grid puzzle, applying glyph-specific transition rules.

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and neighbors using the original board state, with simultaneous updates. For g1, only the clicked cell is affected.

## Retrieved Lessons
- **state-prediction-p01-h06**: Confirms that clicking a g1 cell toggles its own value (0 ↔ 1) without affecting neighbors.
- **state-prediction-p01-h12**: Shows that clicking g1 with value 0 flips it to 1, with no neighbor changes.
- **state-prediction-p01-h16**: Provides general rules for g1, g2, and g3, emphasizing that g1 only affects itself.

## Execution Checklist
1. **Identify the clicked cell**: Button I (row 3, column 3) with glyph g1.
2. **Check the clicked cell's original value**: 0 (from the board state "111100100").
3. **Apply the g1 rule**: Flip the clicked cell (I) from 0 → 1. No neighbors are affected.
4. **Update the board**: Use the original board state for all calculations. Apply changes simultaneously.

## Cautions
- Only the clicked cell is modified for g1; no neighbor effects.
- Must use the original board state for all calculations.
- Changes are applied simultaneously; do not trigger chained clicks.

Current observations and environment feedback always override this skill.