# Valve State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve, using comparison-based delta vectors.

## Possible Strategies
1. Identify the specified valve (V2 in this case).
2. Determine the comparison case between the connected tanks (B and C) based on the initial levels.
3. Retrieve the fixed delta vector for the valve-comparison case pair.
4. Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.

## Retrieved Lessons
- **Valve Delta Vector Application**: Use predefined delta vectors for specific valve-comparison case pairs.
- **V2 LOW Case**: The delta vector for V2 LOW is [-1, -1, +1, 0], as determined by the valve-delta-vector-application skill.
- **Simultaneous Updates**: Ensure all four tanks are updated simultaneously with the delta vector.

## Execution Checklist
1. **Confirm Valve Identity**: The specified valve is V2, connected to tanks B and C.
2. **Evaluate Comparison Case**: 
   - Initial levels: B = 3, C = 9.
   - Since 3 < 9, the comparison case is LOW.
3. **Retrieve Delta Vector**: For V2 LOW, the delta vector is [-1, -1, +1, 0].
4. **Apply Delta Vector**:
   - A: 8 + (-1) = 7
   - B: 3 + (-1) = 2
   - C: 9 + 1 = 10
   - D: 9 + 0 = 9
5. **Clamp Values**: All values are non-negative, so no clamping is needed.

## Cautions
- Assumes the delta vector for V2 LOW is correctly defined as [-1, -1, +1, 0].
- Ensures all tanks are updated simultaneously to maintain consistency.
- No negative values are produced in this case, so clamping is not required.