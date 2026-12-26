# Valve Action Prediction for Water Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve, using pre-defined delta vectors for comparison cases (HIGH/EQUAL/LOW).

## Possible Strategies
1. Identify the valve (V1, V2, or V3) and its associated tank pairs (V1: A-B, V2: B-C, V3: C-D).
2. Determine the comparison case (HIGH, EQUAL, LOW) based on the initial water levels of the associated tanks.
3. Retrieve the pre-defined delta vector for the valve and comparison case.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp any negative values to zero.

## Retrieved Lessons
- **state-prediction-tk08-h15** confirms that for V1 (A-B comparison) in EQUAL case, the delta vector is `[+1, -1, -1, 0]`.
- **state-prediction-tk08-h01** validates this delta vector for V1 EQUAL case with examples showing A increases, B decreases, and C decreases.
- **state-prediction-tk08-h03** and **state-prediction-tk08-h20** provide additional context for delta application patterns, ensuring changes are applied simultaneously and negative values are clamped.

## Execution Checklist
1. **Identify Valve**: Confirm the action is V1 (A-B comparison).
2. **Determine Comparison Case**: Check if A and B are EQUAL (both are 9 in this case).
3. **Retrieve Delta Vector**: Use `[+1, -1, -1, 0]` for V1 EQUAL.
4. **Apply Changes**:
   - A: 9 + 1 = 10
   - B: 9 - 1 = 8
   - C: 7 - 1 = 6
   - D: 9 + 0 = 9
5. **Clamp Values**: All results are non-negative, so no adjustment needed.

## Cautions
- Assumes fixed delta vectors for each valve-comparison case; untested cases may require additional data.
- Requires accurate determination of the comparison case before applying deltas.
- Always clamp results to zero if negative values would otherwise occur.

Current observations and environment feedback always override this skill.