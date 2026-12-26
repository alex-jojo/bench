# Valve State Prediction for Water Level Changes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks after opening a specified valve (V1, V2, or V3), using predefined delta vectors based on the comparison state of the connected tanks, and clamping negative values to zero.

## Possible Strategies
1. Identify the specified valve and its connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the levels of the connected tanks to determine the comparison case (HIGH, EQUAL, LOW)
3. Retrieve the predefined delta vector for the valve and comparison case from the rule table
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any resulting negative values to zero

## Retrieved Lessons
- **valve-delta-application**: Provides core logic for applying delta vectors and clamping negatives to zero.
- **state-prediction-tk02-h10**: Defines comparison case handling for V2 (B-C) with HIGH case delta [-1, 0, 0, 0].
- **state-prediction-tk02-h06**: Shows valve-specific rules for V2 (B-C) with LOW case delta [-1, +1, 0, +1].

## Execution Checklist
1. **Identify Valve**: Confirm the action is V2 (B-C valve).
2. **Determine Comparison Case**: 
   - Compare B (2) and C (2) → EQUAL.
3. **Retrieve Delta Vector**: 
   - Use rule table to find delta for V2 and EQUAL case.
   - If no rule exists, use fallback logic or note unresolved case.
4. **Apply Delta Vector**: 
   - Add delta to each tank's current level.
   - Example: If delta is [0, 0, 0, 0], levels remain [9, 2, 2, 1].
5. **Clamp Negatives**: Ensure all levels are ≥ 0.

## Cautions
- **Unresolved Cases**: No explicit rule for V2 EQUAL in retrieved skills. May require rule table lookup.
- **Delta Vector Assumptions**: If rule table is not accessible, prediction may be incomplete.
- **Environment Feedback**: Always override this skill if new observations contradict assumptions.

Current observations and environment feedback always override this skill.