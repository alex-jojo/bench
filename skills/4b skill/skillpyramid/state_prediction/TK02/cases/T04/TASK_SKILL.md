# Predict Tanks After V3 High

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels after opening valve V3 with a HIGH comparison case based on predefined delta vectors.

## Possible Strategies
1. Identify the valve (V3) and its assigned tanks (C and D).
2. Determine the comparison case between C and D. Since C=10 and D=2, the comparison is HIGH.
3. Retrieve the delta vector for V3 and HIGH comparison case from the rule table.
4. Apply the delta vector to all four tanks [A, B, C, D].
5. Clamp negative values to zero.

## Retrieved Lessons
- **V3 (C/D) HIGH**: Delta [0, 0, +1, 0] (from trajectory H06).
- **Comparison logic**: HIGH means C > D, which is true in the initial state [1, 9, 10, 2].
- **Delta application**: Changes happen simultaneously across all tanks.

## Execution Checklist
- Confirm valve is V3.
- Compare C (10) and D (2) to determine HIGH.
- Apply delta [0, 0, +1, 0] to [A, B, C, D].
- Clamp values to non-negative (no clamping needed here).

## Cautions
- Ensure the comparison_case is correctly determined between C and D.
- Verify the delta vector matches the valve and case from the rule table.
- No conflicting rules found for V3 HIGH in the provided trajectories.