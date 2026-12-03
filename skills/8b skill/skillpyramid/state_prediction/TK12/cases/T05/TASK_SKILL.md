# Tank Level Prediction After Valve Operation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve (V1, V2, or V3) based on comparative adjustments between connected tanks.

## Possible Strategies
1. Identify the valve's connected tanks (V3 connects C and D).
2. Compare the left tank (C) and right tank (D) levels before valve operation.
3. Apply fixed adjustment rules for the specified comparison (EQUAL).
4. Calculate new levels with simultaneous changes and zero-clamping.

## Retrieved Lessons
- **adjust-left-tank-by-comparison**: Adjusts the left tank of a connected pair based on comparison (HIGH: -1, EQUAL: 0, LOW: +1).
- **state-prediction-tk12-h05**: Valve V3 (C-D) uses the same adjustment logic for EQUAL comparisons.
- **state-prediction-tk12-h15**: Tank levels are clamped to ≥0 after adjustments.

## Execution Checklist
- **Valve Identification**: Confirm V3 connects tanks C and D.
- **Comparison Check**: Verify C and D levels are equal (5 and 5).
- **Adjustment Rule**: For EQUAL, no change to the left tank (C remains 5).
- **Clamping**: Ensure no tank levels drop below zero (already satisfied).
- **Final Levels**: Output [A, B, C, D] as [5, 4, 5, 5].

## Cautions
- Assumes valve adjustment rules are fixed per comparison type.
- Requires explicit comparison evaluation before applying changes.
- No cascading effects beyond the connected pair (C-D).

Current observations and environment feedback always override this skill.