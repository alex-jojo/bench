# Tank Level Prediction After Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks (A, B, C, D) after opening a specified valve (V1, V2, or V3) based on comparative adjustments between connected tanks.

## Possible Strategies
1. Identify the valve's connected tanks (B-C for V2)
2. Compare left (B) and right (C) tanks before valve action
3. Apply valve's fixed adjustment based on comparison (LOW)
4. Calculate new levels with min(0, ...) constraint

## Retrieved Lessons
- **adjust-left-tank-by-comparison**: When comparison is LOW (left < right), increase left tank by 1
- **state-prediction-tk12-h04**: Only the left tank of the connected pair is adjusted
- **state-prediction-tk12-h14**: For V2 with LOW comparison, left tank (B) increases by 1

## Execution Checklist
- Verify valve V2 connects tanks B and C
- Confirm comparison is LOW (B=0 < C=10)
- Increase B by 1 (0 → 1)
- Leave C unchanged (10)
- Maintain A=5 and D=5
- Clamp all levels ≥0

## Cautions
- Ensure correct tank pairing for valve (B-C for V2)
- Verify comparison direction (LOW means B < C)
- Apply all adjustments simultaneously
- No cascading effects beyond connected pair

Current observations and environment feedback always override this skill.