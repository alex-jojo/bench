# Valve Level Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on the comparison case (HIGH, EQUAL, LOW) of the connected tanks.

## Possible Strategies
1. **Identify the Valve**: Determine which valve (V1, V2, or V3) is being opened.
2. **Determine Comparison Case**: Compare the levels of the tanks connected to the valve:
   - V1: Compare A and B
   - V2: Compare B and C
   - V3: Compare C and D
   - Use HIGH when left > right, EQUAL when equal, LOW when left < right
3. **Retrieve Delta Vector**: Use the predefined delta vector for the valve and comparison case:
   - **V1 HIGH**: `[+1, 0, -1, +1]`
   - **V1 EQUAL**: `[0, 0, 0, 0]`
   - **V1 LOW**: `[-1, 0, +1, -1]`
   - **V2 HIGH**: `[+1, -1, 0, -1]`
   - **V2 EQUAL**: `[0, 0, 0, 0]`
   - **V2 LOW**: `[-1, +1, 0, +1]`
   - **V3 HIGH**: `[0, 0, +1, -1]`
   - **V3 EQUAL**: `[0, 0, 0, 0]`
   - **V3 LOW**: `[0, 0, -1, +1]`
4. **Apply Delta Vector**: Update all four tanks simultaneously using the delta vector:
   - `next_state[i] = max(0, before[i] + delta[i])`

## Retrieved Lessons
- **Valve V1 HIGH**: `[+1, 0, -1, +1]` (confirmed in state-prediction-tk10-h15)
- **Delta Vector Application**: Use the shared `delta-vector-application` skill for parallel updates and clamping (state-prediction-tk10-h07)
- **Comparison Logic**: Always use the original `before` state for comparison, not updated values (state-prediction-tk10-h16)

## Execution Checklist
1. **Valve Identification**: Confirm action is "V1".
2. **Comparison Case**: Check A (8) > B (6) → HIGH.
3. **Delta Vector**: Retrieve `[+1, 0, -1, +1]` for V1 HIGH.
4. **Apply Changes**:
   - A: 8 + 1 = 9
   - B: 6 + 0 = 6
   - C: 8 - 1 = 7
   - D: 7 + 1 = 8
5. **Clamp Values**: All values are ≥ 0, no adjustments needed.

## Cautions
- **Comparison Timing**: Always use the original `before` state for comparison, not intermediate updates.
- **Delta Scope**: Apply the delta vector to all four tanks regardless of valve connections.
- **Unresolved Cases**: V1 EQUAL and V2 LOW/EQUAL cases lack confirmed rules (state-prediction-tk10-h07).

Current observations and environment feedback always override this skill.