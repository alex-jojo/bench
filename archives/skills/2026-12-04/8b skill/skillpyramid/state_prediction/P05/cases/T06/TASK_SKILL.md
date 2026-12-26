# Board State Prediction for P05 (g3 Click)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g3 cell with value 1 by applying transition rules and simultaneous state updates using the original board.

## Possible Strategies
1. Verify the clicked cell (D) has glyph g3 and value 1
2. Apply g3 transition rule for value 1: toggle the clicked cell itself
3. Maintain all other cells unchanged
4. Confirm changes are applied simultaneously using the original board state

## Retrieved Lessons
- From state-prediction-p05-h06: g3 cells with value 1 toggle themselves only
- From state-prediction-p05-h12: simultaneous updates use original board state
- From state-prediction-p05-g2-toggle: g2 toggling is handled by dedicated skill

## Execution Checklist
- Confirm clicked cell D has glyph g3 and value 1 (original state: 1)
- Apply g3 transition rule for value 1: toggle cell D (1 → 0)
- Keep all other cells (A-I) unchanged
- Verify no unintended modifications to neighboring cells
- Ensure changes are applied simultaneously based on original board (001111011)

## Cautions
- Do not apply g2 toggle rules for g3 cells
- Ensure no chained interactions or delayed effects
- Verify boundary handling (D is not on the rightmost column)
- Use original board state for all calculations

Current observations and environment feedback always override this skill.