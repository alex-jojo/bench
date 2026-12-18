# Valve Action Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a specified valve (V1, V2, or V3) by determining the comparison case between connected tanks and applying standardized delta vectors.

## Possible Strategies
1. Identify the valve (V1/V2/V3) and its connected tanks.
2. Compare the levels of the connected tanks to determine the comparison case (HIGH/EQUAL/LOW).
3. Retrieve the delta vector for the valve and comparison case from predefined rules.
4. Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.

## Retrieved Lessons
- **Valve V2 (B ↔ C) EQUAL Case**: Delta vector is [1, 0, 0, 0] (from state-prediction-tk06-h01).
- **Delta Application**: Use the shared `apply-delta-vector-based-on-comparison` skill to ensure consistent updates across all tanks.
- **Clamping Rule**: If any tank level drops below zero, set it to zero.

## Execution Checklist
1. **Identify Valve**: Confirm action is V2.
2. **Determine Comparison Case**: 
   - Compare B (5) and C (5). Since they are equal, comparison_case is EQUAL.
3. **Retrieve Delta Vector**: 
   - For V2 EQUAL, delta_vector is [1, 0, 0, 0].
4. **Apply Delta Vector**:
   - A: 5 + 1 = 6
   - B: 5 + 0 = 5
   - C: 5 + 0 = 5
   - D: 8 + 0 = 8
5. **Clamp Values**: All values are non-negative, no changes needed.

## Cautions
- Ensure delta vectors are correctly retrieved for the specified valve and comparison case.
- Verify clamping is applied to prevent negative tank levels.
- Validate that the delta vector matches the expected rules for the valve and comparison case.