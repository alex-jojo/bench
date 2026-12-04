# Valve Action Prediction for V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels of tanks A, B, C, D after opening valve V3 based on predefined adjustment patterns for comparison states.

## Possible Strategies
1. Identify valve V3's assigned tanks (C and D)
2. Evaluate the comparison state (LOW indicates C < D)
3. Apply the observed adjustment pattern for V3 in LOW state
4. Clamp negative values to zero

## Retrieved Lessons
- From `state-prediction-tk03-h19`: When V3 is opened and C < D (LOW), the adjustment pattern is [A-1, B+1, C+1, D 0]. However, if A would become negative, it is clamped to zero.
- From `state-prediction-tk03-h08`: Confirms V3's LOW state (C < D) results in A-1, B+1, C+1, D unchanged. Also notes that negative levels must be clamped to zero.

## Execution Checklist
1. Confirm valve V3 is connected to tanks C and D
2. Verify the comparison state is LOW (C < D)
3. Apply the adjustment pattern:
   - A = max(0, A - 1)
   - B = B + 1
   - C = C + 1
   - D remains unchanged
4. Ensure all levels are non-negative after adjustment

## Cautions
- Adjustment patterns are specific to the observed rules in the training data and may not generalize to untested scenarios
- Always clamp negative values to zero as per the problem constraints
- Do not assume adjustment patterns for unobserved comparison states (e.g., C > D for V3)

Current observations and environment feedback always override this skill.