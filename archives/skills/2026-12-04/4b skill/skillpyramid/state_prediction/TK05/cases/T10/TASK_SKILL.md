# Valve Effects Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on the comparison between its assigned tanks.

## Possible Strategies
1. Identify the valve and its assigned tanks (V1: A/B, V2: B/C, V3: C/D).
2. Compare the levels of the assigned tanks to determine the comparison result (HIGH, EQUAL, or LOW).
3. Apply the predefined effect for the valve based on the comparison result.
4. Update all tank levels simultaneously and clamp any negative values to zero.

## Retrieved Lessons
- **Valve Effects Based on Comparison** (valve-effects-comparison-based): Valve effects are strictly tied to the comparison between its connected tanks, with changes applied simultaneously.
- **State Prediction Trajectory H18** (state-prediction-tk05-h18): For V3 (C/D), when C > D (HIGH), D decreases by 1.
- **State Prediction Trajectory H11** (state-prediction-tk05-h11): For V3 (C/D), when C > D (HIGH), D decreases by 1.

## Execution Checklist
- **Identify Valve and Tanks**: V3 is assigned to tanks C and D.
- **Compare Tanks**: C = 7, D = 4 → C > D (HIGH).
- **Apply Effect**: D decreases by 1 (from 4 to 3).
- **Update Levels**: A and B remain unchanged. Final levels: [2, 4, 7, 3].

## Cautions
- Assumes fixed valve effects per comparison; may need adjustment if environment feedback contradicts expected outcomes.
- Only the assigned tanks are affected by the valve's effect.
- Clamp negative values to zero if necessary, though this is not required in this case.