# Valve Action Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve, based on tank comparisons and predefined delta vectors.

## Possible Strategies
1. Identify the valve and its connected tanks (V1: A-B, V2: B-C, V3: C-D).
2. Compare the levels of the connected tanks to determine the comparison case (HIGH, EQUAL, LOW).
3. Apply the predefined delta vector for the valve and comparison case to all four tanks simultaneously.
4. Clamp any negative values to zero.

## Retrieved Lessons
- From **valve-action-rule-application**: Delta vectors are specific to the valve and comparison case. For V2-LOW, the delta is [0, 0, +1, 0] (as per state-prediction-tk12-h15).
- From **state-prediction-tk12-h15**: V2-LOW applies delta [0, 0, +1, 0], increasing C by 1 and leaving others unchanged.
- From **state-prediction-tk12-h20**: Confirms V2-LOW increases C by 1, but also notes discrepancies in other cases.

## Execution Checklist
1. **Identify Valve and Tanks**:
   - V2 connects B and C.
2. **Determine Comparison Case**:
   - Before state: B=3, C=4 → B < C → LOW.
3. **Retrieve Delta Vector**:
   - For V2-LOW, delta is [0, 0, +1, 0].
4. **Apply Delta to All Tanks**:
   - A: 4 + 0 = 4
   - B: 3 + 0 = 3
   - C: 4 + 1 = 5
   - D: 4 + 0 = 4
5. **Clamp Negative Values**:
   - No negatives in this case.

## Cautions
- Ensure the correct delta vector is applied for the valve and comparison case.
- Avoid assuming rules for unobserved comparison cases (e.g., V2-EQUAL).
- Clamp negative values to zero even if the delta suggests otherwise.

Current observations and environment feedback always override this skill.