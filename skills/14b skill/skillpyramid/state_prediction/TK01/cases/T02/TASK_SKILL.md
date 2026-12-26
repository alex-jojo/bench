# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks A, B, C, D after opening a specific valve, based on tank comparisons and predefined delta vectors.

## Possible Strategies
1. Identify the valve being opened (V1, V2, or V3)
2. Compare the assigned tanks for the valve:
   - V1: A vs. B
   - V2: B vs. C
   - V3: C vs. D
3. Classify the comparison as HIGH, LOW, or EQUAL
4. Apply the corresponding delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- From **state-prediction-tk01-h06**: V1's LOW case (A < B) uses delta [-1, +1, 0, 0], increasing B and decreasing A.
- From **valve-action-rule-application-based-on-tank-comparisons**: Delta vectors must be applied to all four tanks simultaneously, with negative values clamped to zero.

## Execution Checklist
1. **Identify Valve**: Confirm the action is V1 (assigned to A and B).
2. **Determine Comparison Case**:
   - Current levels: A=3, B=7 → A < B → LOW.
3. **Retrieve Delta Vector**:
   - From h06: V1's LOW case uses delta [-1, +1, 0, 0].
4. **Apply Delta Vector**:
   - A: 3 + (-1) = 2
   - B: 7 + 1 = 8
   - C: 6 + 0 = 6
   - D: 4 + 0 = 4
5. **Clamp Negative Values**: All results are non-negative.

## Cautions
- This solution assumes the delta vector for V1's LOW case is [-1, +1, 0, 0], based on h06. If this rule is not validated in the current environment, the prediction may be incorrect.
- Ensure that the delta vector is applied to all four tanks simultaneously, as specified in the benchmark rules.
- If no rule exists for a specific valve-comparison case, the prediction may be unreliable.

Current observations and environment feedback always override this skill.