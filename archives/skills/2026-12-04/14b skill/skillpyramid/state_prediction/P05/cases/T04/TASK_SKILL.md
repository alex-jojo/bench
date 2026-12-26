# Predict Glyph Transition for Instance P05

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict board state transitions for instance P05 by applying glyph-specific rules to clicked cells, considering their pre-click value (0 or 1).

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors, using the original board state for simultaneous updates. Prioritize rules with the most evidence, and clip changes at board boundaries.

## Retrieved Lessons
- **state-prediction-p05-h12**: Confirms g2 toggles itself when value is 1; behavior for 0 is untested but other skills suggest it may still toggle.
- **state-prediction-p05-h04**: Observes g2 toggles itself regardless of value (0 or 1).
- **state-prediction-p05-h18**: Confirms g2 toggles itself regardless of value, with examples of both 0→1 and 1→0 transitions.

## Execution Checklist
1. **Identify the clicked cell** (A) and its glyph (g2).
2. **Check the cell's value before the click** (given as 0).
3. **Apply the g2 rule**:
   - Toggle the clicked cell itself (regardless of its value, based on h04 and h18).
   - No neighboring cells are affected for g2.
4. **Clip changes at board boundaries** (not applicable here, as only cell A is toggled).
5. **Update the board state** using the original state before the click.

## Cautions
- Transition rules for g2 when value is 0 are inferred from limited evidence (h04, h18). If the rule differs, predictions may be incorrect.
- Ensure changes are applied simultaneously using the original board state to avoid chained effects.
- Do not assume rules for unobserved scenarios (e.g., g2 with 0 value affecting neighbors).

Current observations and environment feedback always override this skill.