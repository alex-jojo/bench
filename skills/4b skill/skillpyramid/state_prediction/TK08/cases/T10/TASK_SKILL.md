# Valve V2 High Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels after opening valve V2 when the comparison between its assigned tanks (B and C) is HIGH.

## Possible Strategies
1. Identify valve V2 and confirm its assigned tanks (B and C).
2. Compare B and C: since B > C (HIGH), retrieve the delta vector for V2 in HIGH case.
3. Apply the delta vector [0, +1, -1, 0] to all four tanks.
4. Clamp negative values to zero.

## Retrieved Lessons
- **V2 HIGH case delta**: [0, +1, -1, 0] (confirmed in state-prediction-tk08-h13, h15, and h06).
- **Application to all tanks**: Delta vector affects all four tanks simultaneously.
- **Clamping**: Ensure no tank level goes below zero.

## Execution Checklist
- Confirm valve is V2.
- Verify B > C (HIGH comparison).
- Apply delta vector [0, +1, -1, 0] to all tanks.
- Clamp results to zero if negative.

## Cautions
- Ensure delta vector is correctly applied to all tanks, not just B and C.
- Validate that the delta vector matches the observed pattern in the trajectory.
- Current observations and environment feedback always override this skill.