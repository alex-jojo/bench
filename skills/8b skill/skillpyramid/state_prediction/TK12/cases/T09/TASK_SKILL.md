# Tank Level Prediction After Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks (A, B, C, D) after opening a specified valve (V1, V2, or V3) based on a comparison between connected tanks.

## Possible Strategies
1. Identify the valve's connected tank pair (V2 → B and C)
2. Compare the left tank (B) to the right tank (C) using the given comparison (HIGH)
3. Apply the adjustment rule for HIGH comparison: decrease the left tank (B) by 1
4. Ensure all levels remain non-negative by clamping values to zero if necessary

## Retrieved Lessons
- **adjust-left-tank-by-comparison**: When comparison is HIGH, decrease the left tank by 1. When EQUAL, no change. When LOW, increase the left tank by 1.
- **state-prediction-tk12-h15**: Valves affect only their connected pair, with the right tank remaining unchanged.
- **state-prediction-tk12-h05**: Valve V2 (B-C) follows the same adjustment logic as other valves, with adjustments applied to the left tank based on comparison.

## Execution Checklist
- **Valve Identification**: Confirm V2 connects B and C
- **Comparison Check**: Verify B (9) > C (3) = HIGH
- **Adjustment Application**: Decrease B by 1 → 9 → 8
- **Clamping Check**: Ensure all levels ≥ 0 (no changes needed)
- **Final Levels**: [A=8, B=8, C=3, D=4]

## Cautions
- Assumes consistent adjustment rules across instances
- Requires correct tank pairing for comparison
- No cascading effects beyond the connected pair
- Levels cannot drop below zero

Current observations and environment feedback always override this skill.