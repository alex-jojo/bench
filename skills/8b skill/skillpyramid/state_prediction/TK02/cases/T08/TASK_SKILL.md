# Predict Tank Levels After Valve Operation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve (V1, V2, or V3) with a given comparison case (HIGH, EQUAL, or LOW).

## Possible Strategies
1. **Identify the Valve**: Confirm the specified valve (V3 in this case).
2. **Determine Comparison Case**: Compare the tanks connected to the valve (C and D for V3). Since the comparison is EQUAL, apply the corresponding delta vector.
3. **Retrieve Delta Vector**: Use the rule for V3 with EQUAL comparison case, which is [-1, -1, +1, 0].
4. **Apply Delta Simultaneously**: Adjust all four tanks using the delta vector and clamp values to ≥0.

## Retrieved Lessons
- **Valve Delta Rules**: For V3 with EQUAL comparison, the delta vector is [-1, -1, +1, 0]. This is derived from observed examples in trajectory data.
- **Delta Application**: All four tanks receive the full delta vector simultaneously, even if not directly connected to the valve.
- **Clamping Values**: Ensure all tank levels are non-negative after applying deltas.

## Execution Checklist
- **Valve Identity**: Confirm action is V3.
- **Comparison Case**: Verify C and D are equal (9 == 9).
- **Delta Vector**: Apply [-1, -1, +1, 0] to [A, B, C, D].
- **Clamp Values**: Ensure no tank level is negative.

## Cautions
- Assumes delta vectors are defined for all comparison cases.
- Requires exact rule table access for accurate delta retrieval.
- No adjustments for unobserved cases (HIGH or LOW for V3).

Current observations and environment feedback always override this skill.