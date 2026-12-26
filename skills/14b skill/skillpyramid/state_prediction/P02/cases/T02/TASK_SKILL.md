# State Prediction for P02 (g1 Click)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict board state transitions for instance P02 when clicking a g1 cell with value 1

## Possible Strategies
Apply glyph-specific rules for g1: when a g1 cell with value 1 is clicked, flip the cell itself and its down neighbor (if in bounds). Use original board values for simultaneous updates.

## Retrieved Lessons
- state-prediction-p02-h01: Confirmed that g1 with value 1 flips self and down neighbor (observed in F and A clicks)
- state-prediction-p02-h12: Confirmed g1 with value 1 flips self and down neighbor (observed in F click)
- state-prediction-p02-h03: Confirmed g1 with value 1 flips self and down neighbor (observed in A and F clicks)

## Execution Checklist
1. Verify clicked cell is F (row 2, column 3) with glyph g1
2. Confirm clicked value is 1 (from board state 111011010)
3. Apply rule: flip cell F (index 5) and its down neighbor I (index 8)
4. Maintain original values for all other cells
5. Clip at board boundaries (no effect here as I is valid)

## Cautions
- Conflicting rules exist for g1 (some sources suggest only self-flip)
- Boundary clipping applies if down neighbor is out of bounds
- No evidence for g1 clicked on 0-value cells

Current observations and environment feedback always override this skill.