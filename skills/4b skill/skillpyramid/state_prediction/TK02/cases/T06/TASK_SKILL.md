# Valve V2 High Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V2 with a HIGH comparison between B and C.

## Possible Strategies
1. Identify the specified valve (V2).
2. Compare B and C to determine the comparison case (HIGH).
3. Retrieve the delta vector for V2 in HIGH case from the rule table.
4. Apply the delta vector to all four tanks [A, B, C, D] simultaneously.
5. Clamp negative values to zero.

## Retrieved Lessons
- **V2 HIGH case delta**: [-1, 0, 0, 0] (from state-prediction-tk02-h13)
- **Comparison logic**: HIGH when B > C (from state-prediction-tk02-h03)

## Execution Checklist
- Confirm valve is V2.
- Compare B (7) and C (4): B > C → HIGH.
- Apply delta vector [-1, 0, 0, 0] to [1, 7, 4, 8].
- Clamp negative values to zero.

## Cautions
- Assumes rule table exists and is consistent with retrieved skills.
- Clamps negative values to zero as per problem constraints.
- Resolves conflicts by using the most relevant rule from retrieved skills.

Current observations and environment feedback always override this skill.