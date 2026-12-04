# Valve V2 Action Prediction for B < C (LOW)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels of tanks A, B, C, D after opening valve V2 when the comparison between B and C is LOW (B < C).

## Possible Strategies
1. Identify V2's assigned tanks (B and C)
2. Confirm the comparison state is LOW (B < C)
3. Apply the adjustment pattern from state-prediction-tk03-h18: [-1, -1, +1, 0] for A, B, C, D
4. Clamp any negative values to zero

## Retrieved Lessons
- From **state-prediction-tk03-h18**: When V2 is opened and B < C (LOW), apply [-1, -1, +1, 0] to tanks A, B, C, D. If this would cause B < 0, clamp B to 0.
- From **valve-comparison-adjustment-pattern**: Changes are deterministic and depend solely on the comparison state of the assigned tanks.

## Execution Checklist
1. Verify the valve is V2 and the comparison is LOW (B < C)
2. Apply the following changes:
   - A = A - 1
   - B = B - 1
   - C = C + 1
   - D = D
3. Clamp any negative values to zero
4. Return the new levels [A, B, C, D]

## Cautions
- This rule is derived from trajectory H18 and may not apply to other instances without validation
- No evidence exists for V2's behavior when B < C in other contexts
- Always verify against environment feedback if available

Current observations and environment feedback always override this skill.