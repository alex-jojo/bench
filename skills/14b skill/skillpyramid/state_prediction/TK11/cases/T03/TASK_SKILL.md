# Valve State Prediction for TK11

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks after opening a specified valve (V1, V2, or V3) based on predefined delta vectors for specific comparison cases (HIGH/LOW/EQUAL), with nonnegative clamping.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare assigned tanks to determine the case (HIGH, LOW, EQUAL)
3. Retrieve the predefined delta vector for the valve-case combination
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative tank levels to zero

## Retrieved Lessons
- **valve-comparison-delta-application**: Applies delta vectors to all tanks and clamps negative values to zero.
- **state-prediction-tk11-h01**: Defines delta rules for V1 (EQUAL, LOW, HIGH) and V2 (HIGH), but lacks V2-EQUAL data.
- **state-prediction-tk11-h06**: Confirms V2-HIGH delta as [0, 0, 0, -1], but no V2-EQUAL rule is documented.

## Execution Checklist
1. **Identify valve**: Confirm action is V2 (assigned to B-C).
2. **Determine comparison case**: Given as EQUAL (B=1, C=1).
3. **Retrieve delta vector**: 
   - No explicit rule exists for V2-EQUAL in retrieved skills.
   - Assume delta vector is [0, 0, 0, 0] (no change) due to lack of data.
4. **Apply delta vector**: Add [0, 0, 0, 0] to [5, 1, 1, 1] → [5, 1, 1, 1].
5. **Clamp negative values**: No negatives, so final state is [5, 1, 1, 1].

## Cautions
- Missing delta rules for V2-EQUAL may lead to incorrect predictions.
- Assumes no change for unobserved cases, which may not align with actual rules.
- Requires predefined delta vectors for all valve-case combinations.

Current observations and environment feedback always override this skill.