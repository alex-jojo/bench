# Valve Effect Prediction for V2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V2, given the initial levels and the comparison between tanks B and C.

## Possible Strategies
1. Determine the comparison result (EQUAL) between tanks B and C.
2. Apply the valve effect rule for V2 based on the comparison.
3. Adjust the tank levels according to the valve's change rules.
4. Clamp all tank levels to ≥0 if negative.

## Retrieved Lessons
- **Valve-comparison-pattern**: Generalized approach to determine valve effects based on tank comparisons.
- **State-prediction-tk02-h13**: Specific rule for V2 when B == C (EQUAL), where C increases by 1.

## Execution Checklist
1. **Identify Comparison**: Check if tanks B and C are equal (EQUAL). In this case, B=2, C=2 → EQUAL.
2. **Apply V2 Rule**: For V2 with EQUAL comparison, C increases by 1 (from state-prediction-tk02-h13).
3. **Adjust Levels**: 
   - Tank A: Unchanged (9)
   - Tank B: Unchanged (2)
   - Tank C: Increases by 1 → 2 + 1 = 3
   - Tank D: Unchanged (1)
4. **Clamp Levels**: All values are non-negative, so no changes needed.

## Cautions
- The effect for EQUAL comparison is not explicitly defined in all retrieved skills, but generalized patterns (valve-comparison-pattern) are used for resolution.
- Ensure only the specified valve (V2) is active; other valves remain inactive.
- If the comparison were HIGH or LOW, different rules would apply, but these are not tested in this scenario.
- Always verify that tank levels remain non-negative after adjustments.

Current observations and environment feedback always override this skill.