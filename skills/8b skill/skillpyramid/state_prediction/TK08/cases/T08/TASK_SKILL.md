# Valve Operation Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve with a given comparison case between its connected tanks.

## Possible Strategies
1. Identify the valve (V2) and its connected tanks (B and C).
2. Determine the comparison case (LOW) based on the before state [9, 7, 8, 8] (B=7 < C=8).
3. Retrieve the delta vector for V2 LOW from the shared skill.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp negative values to zero.

## Retrieved Lessons
- **Valve Delta Vectors for Comparison Cases**: Use the standardized delta vector for V2 LOW, which is [0, +1, +1, 0].
- **Clamping Behavior**: Ensure all values are ≥0 after applying deltas.

## Execution Checklist
1. **Confirm Valve**: Valve V2 connects tanks B and C.
2. **Evaluate Comparison Case**: B=7 < C=8 → LOW.
3. **Retrieve Delta Vector**: For V2 LOW, the delta vector is [0, +1, +1, 0].
4. **Apply Deltas**:
   - A: 9 + 0 = 9
   - B: 7 + 1 = 8
   - C: 8 + 1 = 9
   - D: 8 + 0 = 8
5. **Clamp Values**: All values are already ≥0.

## Cautions
- Ensure the delta vector is correctly applied to all four tanks.
- Verify the comparison case calculation before applying deltas.
- No negative values in the final state due to clamping.

Current observations and environment feedback always override this skill.