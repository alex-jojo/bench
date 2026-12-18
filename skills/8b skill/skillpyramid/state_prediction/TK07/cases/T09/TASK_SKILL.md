# Valve Level Prediction Task

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve based on comparison cases between connected tanks.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3) and its connected tanks.
2. Compare the levels of the connected tanks to determine the comparison case (HIGH/EQUAL/LOW).
3. Retrieve the predefined delta vector for the valve and comparison case.
4. Apply the delta vector to all four tanks simultaneously, clamping values to zero if negative.

## Retrieved Lessons
- **Valve Delta Rules (state-prediction-tk07-h04):** V1's HIGH case has a delta of [0, -1, +1, 0]. EQUAL cases for all valves are unresolved.
- **Delta Vector Selection (state-prediction-tk07-h11):** V1's HIGH case delta is [0, -1, +1, 0], but EQUAL cases are not observed.
- **Comparison Case Determination (state-prediction-tk07-h16):** For V1, compare A and B. EQUAL case requires a delta vector not explicitly defined in the retrieved skills.
- **Delta Application (state-prediction-tk07-h06):** V1's LOW case delta is [0, +1, -1, 0], but EQUAL case is unresolved.

## Execution Checklist
1. **Identify Valve:** Confirm the action is V1 (connected to tanks A and B).
2. **Determine Comparison Case:** Compare A=3 and B=3 → EQUAL.
3. **Retrieve Delta Vector:** No explicit delta vector for V1's EQUAL case is provided in the retrieved skills. Assume no change (delta [0, 0, 0, 0]) due to unresolved cases.
4. **Apply Delta:** Add delta [0, 0, 0, 0] to [A, B, C, D] → [3, 3, 4, 9].
5. **Clamp Values:** All values are non-negative, so no clamping needed.

## Cautions
- The EQUAL case for V1 is unresolved in the retrieved skills. This solution assumes no change, which may not align with unobserved rules.
- Ensure the comparison case is correctly identified based on the before state.
- If additional delta vectors are available, update the delta application step accordingly.

Current observations and environment feedback always override this skill.