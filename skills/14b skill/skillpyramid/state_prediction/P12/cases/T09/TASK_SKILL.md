# State Prediction for Glyph-Based Button Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific button (F) with glyph g1, applying simultaneous neighbor updates based on the original board state.

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and pre-click value (0)
2. Apply the universal cell-value-flip operation to toggle the clicked cell
3. Use glyph-specific rules for g1: when clicked on 0, only the clicked cell is flipped; when clicked on 1, the right neighbor is flipped (if within bounds)

## Retrieved Lessons
- **cell-value-flip**: Provides atomic toggle operation for the clicked cell (F) from 0→1
- **state-prediction-p12-h09**: Demonstrates that for g1 on 0, only the clicked cell is flipped
- **state-prediction-p12-h06**: Conflicting rule for g1 on 0 (flips clicked and down neighbor), but h09's rule is prioritized based on direct evidence

## Execution Checklist
1. Confirm the clicked cell (F) has value 0 and glyph g1
2. Apply [reuse skill: cell-value-flip] to toggle F from 0→1
3. No neighbor updates required for g1 on 0 (based on h09's rule)
4. Apply all changes simultaneously using the original board state (011110101)
5. Clip updates at board boundaries (no out-of-bounds changes)

## Cautions
- Must apply all changes simultaneously from the original state (011110101)
- Neighbor updates depend on pre-click value (0/1) and glyph-specific rules
- Avoid assuming chained reactions or unobserved rules for g1 on 0

Current observations and environment feedback always override this skill.