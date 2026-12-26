# State Prediction for g2 Click in Instance P12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict board state changes after clicking a g2 cell with value 1 in instance P12, following glyph-specific transition rules

## Possible Strategies
Apply glyph-specific transition rules for g2 when clicking a 1, toggling the cell and adjacent cells based on shared rules from retrieved state prediction skills

## Retrieved Lessons
- **cell-toggle**: Core mechanism for flipping cell values between 0 and 1
- **state-prediction-p12-h11**: General framework for glyph-specific transition rules
- **state-prediction-p12-h12**: Specific evidence that clicking g2 cell E (value 1) toggles itself, cell above (B), and cell to the left (D)

## Execution Checklist
1. Confirm clicked cell is g2 with value 1 (E in this case)
2. Toggle clicked cell (E) using [reuse skill: cell-toggle]
3. Toggle cell above (B) if within bounds
4. Toggle cell to the left (D) if within bounds
5. Apply all changes simultaneously using original board state
6. Clip changes at board boundaries (no out-of-bounds modifications)

## Cautions
- Transition rules differ for g2 when clicking 0 vs 1
- Changes must be applied simultaneously using original board state
- Boundary cells have limited neighbors to toggle (e.g., no cell above for row 1 or left for column 1)

Current observations and environment feedback always override this skill.