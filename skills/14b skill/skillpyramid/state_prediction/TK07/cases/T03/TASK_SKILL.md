# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks [A, B, C, D] after opening a specific valve (V1, V2, or V3), based on the initial state and the comparison case between connected tanks.

## Possible Strategies
1. Identify the valve (V1, V2, or V3) and its connected tanks
2. Compare the connected tanks to determine the comparison case (HIGH, EQUAL, LOW)
3. Retrieve the delta vector for the valve and comparison case from lower-level skills
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- From **valve-action-rules-based-on-tank-comparison**: Delta vectors are applied to all four tanks simultaneously, with negative levels clamped to zero.
- From **state-prediction-tk07-h06**: For V1 with HIGH (A > B), the delta is [0, -1, +1, 0], decreasing B by 1 and increasing C by 1.
- From **state-prediction-tk07-h04**: Confirms the delta [0, -1, +1, 0] for V1 when A > B (HIGH).

## Execution Checklist
1. **Identify Valve**: Confirm the specified valve is V1 (connected to A and B).
2. **Determine Comparison Case**: 
   - Compare A (7) and B (5). Since 7 > 5, the comparison case is HIGH.
3. **Retrieve Delta Vector**: 
   - From state-prediction-tk07-h06, the delta for V1 with HIGH is [0, -1, +1, 0].
4. **Apply Delta Vector**:
   - A: 7 + 0 = 7
   - B: 5 - 1 = 4
   - C: 10 + 1 = 11
   - D: 3 + 0 = 3
5. **Clamp Negative Values**: All results are non-negative, so no clamping needed.

## Cautions
- This solution assumes the delta vector [0, -1, +1, 0] is correct for V1 with HIGH. If other rules exist for this case, they should be applied instead.
- Only the specified valve (V1) is opened; other valves remain inactive.
- Negative tank levels are clamped to zero after applying changes.

Current observations and environment feedback always override this skill.