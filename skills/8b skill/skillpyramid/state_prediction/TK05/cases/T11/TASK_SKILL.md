# Valve State Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on standardized delta rules derived from tank comparisons (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the valve action (V2 in this case) and its connected tanks (B and C).
2. Compare the levels of the connected tanks (B=9 vs C=2) to determine the comparison case (HIGH).
3. Retrieve the delta vector for V2 with HIGH comparison: [0, 0, +1, 0].
4. Apply the delta vector to all four tanks simultaneously with zero-clamping.

## Retrieved Lessons
- **Valve Delta Rules**: Use [0, 0, +1, 0] for V2 HIGH (B > C) as per valve-delta-rule-comparison-cases.
- **Consistency**: Deltas apply to all four tanks regardless of valve connectivity.
- **Clamping**: Ensure all levels are ≥0 after updates.

## Execution Checklist
- **Valve Identity**: Confirm action is V2 (connected to B and C).
- **Comparison Case**: Verify B (9) > C (2) = HIGH.
- **Delta Vector**: Apply [0, 0, +1, 0] to [A, B, C, D].
- **Zero-Clamping**: Ensure no negative values (already satisfied here).

## Cautions
- **Unresolved Cases**: No untested scenarios for V2 HIGH in this context.
- **Dependency**: Relies on accurate comparison determination between connected tanks.

Current observations and environment feedback always override this skill.