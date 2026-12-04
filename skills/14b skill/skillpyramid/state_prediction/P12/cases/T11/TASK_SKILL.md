# Predict Glyph Transition for Instance P12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell (G) with glyph g3 in instance P12, considering value-dependent transition rules

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell's value, propagate changes to neighbors based on original board state, and compute final state

## Retrieved Lessons
- **cell-toggle**: Value inversion mechanism for cell state changes (toggles 0 ↔ 1)
- **state-prediction-p12-h12**: Confirmed that g3 cells only toggle themselves (no neighbor effects)
- **state-prediction-p12-h11**: Simultaneous update logic for board state using original values

## Execution Checklist
1. Identify clicked cell G (row 3, column 1) with glyph g3
2. Check pre-click value of G: 1 (from initial observation)
3. Apply g3 rule: Toggle only the clicked cell (G) using [reuse skill: cell-toggle]
4. Maintain original board state for simultaneous updates
5. Clip changes at board boundaries (no out-of-bounds modifications)
6. Final board state will have G flipped from 1 → 0, all other cells unchanged

## Cautions
- Transition rules for g3 are value-agnostic (works for both 0 and 1)
- No neighbor cells are affected for g3 clicks
- Always use original board state for simultaneous updates
- Boundary clipping is automatically handled by the rules

Current observations and environment feedback always override this skill.