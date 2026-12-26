# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels [A, B, C, D] after opening a specified valve (V1, V2, or V3) based on initial levels and the comparison state (HIGH, EQUAL, LOW) of the valve's connected tanks.

## Possible Strategies
1. Identify the valve's connected tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare the initial levels of the connected tanks to determine the comparison state
3. Apply predefined delta changes based on the valve and comparison state
4. Clamp any negative tank levels to zero

## Retrieved Lessons
- From **state-prediction-tk06-h08**: When V1 is opened and A > B (HIGH), A increases by 1, B remains unchanged, C decreases by 1, and D increases by 1. Example: [6,2,2,8] → [7,2,1,9].
- From **state-prediction-tk06-h06**: Confirms V1 HIGH case applies [A+1, B=, C-1, D+1]. Example: [4,2,2,6] → [5,2,1,7].
- From **valve-driven-state-prediction-pattern**: Emphasizes that changes apply to all tanks simultaneously and negative levels must be clamped to zero.

## Execution Checklist
1. **Identify valve and comparison state**:
   - Given: Valve V1, comparison state HIGH (A > B)
2. **Apply V1 HIGH rule**:
   - A = A + 1
   - B = B
   - C = C - 1
   - D = D + 1
3. **Clamp negative levels**:
   - If any tank level is negative, set to 0 (not needed in this case)
4. **Calculate final levels**:
   - Initial: [10, 6, 4, 10]
   - After changes: [11, 6, 3, 11]

## Cautions
- Some valve-comparison state combinations (e.g., V1 EQUAL/LOW) are not fully documented in retrieved skills and may require extrapolation.
- Always clamp negative levels to zero after applying changes.
- The observed rules may not cover all edge cases, and untested scenarios should be treated with caution.

Current observations and environment feedback always override this skill.