# Predict Valve Effect on Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve with a given comparison case, using predefined delta vectors for each valve-comparison pair.

## Possible Strategies
1. **Identify the Valve**: Confirm the valve (V1, V2, or V3) to determine its connected tanks.
2. **Determine Comparison Case**: Compare the levels of the connected tanks to determine if the comparison is HIGH, EQUAL, or LOW.
3. **Retrieve Delta Vector**: Use the valve's pre-defined delta vector for the determined comparison case.
4. **Apply Delta Vector**: Apply the delta vector to all four tanks simultaneously.
5. **Enforce Non-Negative Values**: Clamp any resulting negative values to zero.

## Retrieved Lessons
- **Valve V2 HIGH (B > C)**: Delta vector is `[-1, 0, 0, 0]` (based on trajectory H05, Step 1 where B=10 > C=7, A decreases by 1, others unchanged).
- **Delta Application**: All four tanks receive the full delta vector simultaneously, regardless of their connection to the valve.
- **Clamping Values**: Ensure all tank levels are non-negative after applying deltas.

## Execution Checklist
- **Confirm Valve**: Ensure the action is V2.
- **Check Comparison**: Verify B (7) > C (4) → HIGH.
- **Apply Delta**: Use `[-1, 0, 0, 0]` for V2 HIGH.
- **Calculate New Levels**:
  - A: 1 + (-1) = 0
  - B: 7 + 0 = 7
  - C: 4 + 0 = 4
  - D: 8 + 0 = 8
- **Clamp Values**: All values are non-negative.

## Cautions
- **Delta Consistency**: Ensure the delta vector matches the observed examples in trajectory data.
- **Comparison Accuracy**: Double-check the comparison case (B > C) to avoid incorrect delta application.
- **Non-Negative Enforcement**: Clamp all values to zero if they fall below zero after applying deltas.

Current observations and environment feedback always override this skill.