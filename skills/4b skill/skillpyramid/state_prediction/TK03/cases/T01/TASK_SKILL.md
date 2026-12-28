# Valve Delta Application Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on the comparison case between its assigned tanks.

## Possible Strategies
1. **Identify the Valve**: Extract the valve from the action input (e.g., "V2").
2. **Determine Comparison Case**: Compare the assigned tanks (B and C for V2) to determine if they are HIGH, EQUAL, or LOW.
3. **Retrieve Delta Vector**: Use the valve-specific delta vector for the determined comparison case.
4. **Apply Delta**: Update all four tanks simultaneously using the delta vector, clamping any negative values to zero.
5. **Output Result**: Return the new tank levels after applying the delta.

## Retrieved Lessons
- **Valve V2 (B-C)**: For **EQUAL** comparison, the delta vector is `[-1, 0, -1, 0]` (from state-prediction-tk03-h01 and state-prediction-tk03-h11).
- **Delta Application**: All tanks are updated simultaneously, even if only two are directly involved (as per state-prediction-tk03-h11).
- **Clamping**: Negative values are clamped to zero (as specified in the benchmark rules).

## Execution Checklist
1. **Identify Valve**: Confirm the valve is "V2".
2. **Compare Tanks B and C**: Since the initial levels are [1, 6, 6, 8], B=6 and C=6 → **EQUAL**.
3. **Apply Delta Vector**: Use `[-1, 0, -1, 0]` for V2 and EQUAL.
4. **Update Tanks**:
   - A: max(0, 1 + (-1)) = 0
   - B: 6 + 0 = 6
   - C: 6 + (-1) = 5
   - D: 8 + 0 = 8
5. **Output Result**: [0, 6, 5, 8]

## Cautions
- Ensure the delta vector is correctly retrieved from the rules for the specified valve and comparison case.
- Verify that all tanks are updated simultaneously, even if only two are directly involved.
- Clamp negative values to zero as specified, even if the delta vector suggests a decrease.
- This skill assumes consistent rules for tested cases; unverified scenarios may require further validation.