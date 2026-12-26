# Valve Action Prediction for Water Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve, based on pre-defined delta vectors for valve-comparison case pairs.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the relevant tanks to determine the comparison case (HIGH, EQUAL, LOW)
3. Retrieve the pre-defined delta vector for the valve and comparison case
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- From **state-prediction-tk08-h15**: V1's HIGH case (A > B) applies delta [0, +1, 0, 0] (B increases by 1)
- From **state-prediction-tk08-h01**: Confirms V1's HIGH case uses [0, +1, 0, 0] (B increases by 1)
- From **state-prediction-tk08-h16**: V1's HIGH case uses [0, +1, 0, 0] (B increases by 1)

## Execution Checklist
1. **Identify valve**: Confirm action is V1 (assigned to A-B)
2. **Determine comparison case**: Check if A > B (HIGH) using before state [7, 5, 7, 6] → A=7, B=5 → HIGH
3. **Retrieve delta vector**: For V1-HIGH, use [0, +1, 0, 0]
4. **Apply changes**:
   - A: 7 + 0 = 7
   - B: 5 + 1 = 6
   - C: 7 + 0 = 7
   - D: 6 + 0 = 6
5. **Clamp negatives**: All values are non-negative, no clamping needed

## Cautions
- Assumes rule tables are complete and accessible for the specified valve and comparison case
- Does not handle dynamic rule changes or missing delta definitions
- Only the specified valve is active; other valves remain closed

Current observations and environment feedback always override this skill.