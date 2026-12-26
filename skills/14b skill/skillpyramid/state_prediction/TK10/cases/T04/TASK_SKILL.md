# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels of four tanks after opening a specified valve, based on comparison cases (HIGH, EQUAL, LOW) and predefined delta rules.

## Possible Strategies
1. Identify the valve and its assigned tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the case (HIGH, EQUAL, or LOW)
3. Retrieve the delta vector for the valve and comparison case from observed rules
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative tank levels to 0

## Retrieved Lessons
- From **state-prediction-tk10-h07**: When V1 is opened and A < B (LOW), the delta is [0, -1, 0, +1] (B decreases by 1, D increases by 1).
- From **state-prediction-tk10-h06**: Confirms V1 LOW case uses [0, -1, 0, +1] (e.g., [6,9,6,6] → [6,8,6,7]).
- From **valve-comparison-delta-framework**: Changes are applied atomically and must be clamped to non-negative values.

## Execution Checklist
1. **Identify Valve**: Confirm the action is V1 (assigned to A and B).
2. **Determine Comparison Case**: 
   - Compare A (4) and B (6) → A < B → Case: LOW.
3. **Retrieve Delta Vector**: 
   - For V1 LOW, delta is [0, -1, 0, +1].
4. **Apply Delta to All Tanks**:
   - A: 4 + 0 = 4
   - B: 6 - 1 = 5
   - C: 7 + 0 = 7
   - D: 7 + 1 = 8
5. **Clamp Levels**: All results are non-negative, so no adjustment needed.

## Cautions
- Requires accurate comparison case detection (e.g., LOW for A < B).
- Assumes predefined delta rules for the valve-comparison case (not all cases are tested).
- Does not account for unobserved cases (e.g., V1 EQUAL or HIGH).

Current observations and environment feedback always override this skill.