# Valve Effect Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve (V1, V2, or V3) based on comparative adjustments between connected tanks.

## Possible Strategies
1. Identify the connected tank pair for the specified valve (V1: A-B, V2: B-C, V3: C-D)
2. Compare the left and right tanks using the provided comparison result (HIGH, EQUAL, LOW)
3. Apply the valve-specific adjustment rule:
   - For LOW comparison: Increase left tank by 1
   - For EQUAL comparison: No change
   - For HIGH comparison: Decrease left tank by 1
4. Clamp all tank levels to ≥0 after adjustments
5. Leave the right tank of the connected pair unchanged

## Retrieved Lessons
- The left tank of the connected pair is adjusted based on comparison (adjust-left-tank-by-comparison)
- Only the specified valve is activated, with no cascading effects beyond the connected pair (state-prediction-tk12-h15)
- Tank levels are clamped to zero if negative (state-prediction-tk12-h14)

## Execution Checklist
- Verify the valve (V3) connects tanks C and D
- Confirm comparison result is LOW (C < D)
- Increase left tank (C) by 1: 3 → 4
- Leave right tank (D) unchanged: 4 → 4
- Clamp all levels to ≥0 (no negative values)
- Output final levels in [A, B, C, D] order

## Cautions
- Assumes fixed adjustment rules per valve
- Requires accurate initial comparison assessment
- No cascading effects beyond the connected pair
- Levels cannot drop below zero

Current observations and environment feedback always override this skill.