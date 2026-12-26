# Valve Equal Adjustment Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening valve V1 when the connected tanks (A and B) are in an EQUAL comparison state.

## Possible Strategies
1. Verify the EQUAL comparison between tanks A and B.
2. Apply V1's fixed adjustment pattern for EQUAL comparisons (increase the right tank by 1).
3. Clamp values to ensure no tank level drops below zero.

## Retrieved Lessons
- **valve-comparison-adjustment**: For EQUAL comparisons, increase the right tank by 1.
- **state-prediction-tk01-h16**: Only the specified valve (V1) is active; other valves remain inactive.
- **state-prediction-tk01-h11**: Adjustments apply simultaneously to connected tanks (A and B).

## Execution Checklist
- **Verify Comparison**: Confirm A and B are equal (6 == 6).
- **Apply Adjustment**: Increase B by 1 (6 → 7). A remains unchanged.
- **Clamp Values**: Ensure all levels are non-negative (A=6, B=7, C=4, D=7).

## Cautions
- Assumes correct application of EQUAL adjustment rules for V1.
- Ensures no negative tank levels after adjustments.
- Only V1 is active; other valves (V2, V3) have no effect.