# Valve V2 Low Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels after opening valve V2 with a comparison case of LOW between tanks B and C.

## Possible Strategies
1. Identify valve V2 and its assigned tanks (B and C).
2. Compare B and C levels to determine the comparison case (LOW).
3. Retrieve the delta vector for V2 in the LOW case.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp negative values to zero.

## Retrieved Lessons
- **Valve V2 in LOW case**: Delta vector [0, -1, 0, 0] (from state-prediction-tk08-h10) or [0, 0, 0, 0] (from state-prediction-tk08-h13). Discrepancy in rules requires validation.
- **Clamping**: Ensure all tank levels are non-negative.

## Execution Checklist
- Confirm valve is V2.
- Compare B (7) and C (8) levels: B < C → LOW.
- Apply delta vector [0, -1, 0, 0] (B decreases by 1) or [0, 0, 0, 0] (no change).
- Clamp results to zero if negative.

## Cautions
- Conflicting delta vectors between retrieved skills (h10 vs h13) require verification.
- Current observation overrides skill logic; use trajectory data for accuracy.
- If delta is [0, -1, 0, 0], final levels would be [9, 6, 8, 8]. If delta is [0, 0, 0, 0], levels remain [9, 7, 8, 8].