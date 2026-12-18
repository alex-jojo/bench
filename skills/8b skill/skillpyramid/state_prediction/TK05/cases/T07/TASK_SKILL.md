# Valve Level Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on predefined delta rules and tank comparisons.

## Possible Strategies
1. **Identify Valve**: Confirm the valve action (V1, V2, or V3) and its connected tanks.
2. **Determine Comparison Case**: Compare the left and right tanks connected to the valve (e.g., A vs B for V1).
3. **Retrieve Delta Vector**: Use the standardized delta vector from `valve-delta-rule-comparison-cases` for the valve and comparison case.
4. **Apply Delta**: Update all four tanks simultaneously using `max(0, before[i] + delta[i])`.

## Retrieved Lessons
- **Valve Delta Rules**: Use predefined delta vectors for each valve and comparison case (HIGH, EQUAL, LOW) as defined in `valve-delta-rule-comparison-cases`.
- **Delta Application**: Apply the same delta vector to all four tanks in [A, B, C, D] order, even if the valve only connects to two tanks.
- **Clamping**: Ensure all resulting levels are non-negative by using `max(0, ...)`.

## Execution Checklist
- **Valve Identity**: Confirm the valve action is V1, V2, or V3.
- **Comparison Case**: Verify the comparison (HIGH, EQUAL, LOW) between the valve's connected tanks.
- **Delta Vector**: Retrieve the correct delta vector from `valve-delta-rule-comparison-cases`.
- **Simultaneous Updates**: Apply all four deltas at once to ensure consistency.
- **Clamping**: Set any negative results to zero.

## Cautions
- **Unresolved Cases**: Rules for V1 EQUAL/HIGH, V2 EQUAL/HIGH, and V3 EQUAL/HIGH may vary and are untested.
- **Consistency**: Always apply the same delta vector to all four tanks regardless of valve connectivity.
- **Clamping**: Negative results must be clamped to zero to avoid invalid levels.

Current observations and environment feedback always override this skill.