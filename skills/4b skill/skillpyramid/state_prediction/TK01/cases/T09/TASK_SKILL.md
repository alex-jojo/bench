# Valve-Driven Tank State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve (V2) based on comparative tank levels (LOW) and predefined valve effects.

## Possible Strategies
1. Identify valve V2's connected tanks (B and C).
2. Compare B and C: B=2, C=5 → LOW (B < C).
3. Apply V2's effect for LOW: B-1, C+1.
4. Clamp all tank levels to zero if necessary.

## Retrieved Lessons
- **Valve V2 (B/C)**: For LOW comparison (B < C), decrease B by -1 and increase C by +1 (state-prediction-tk01-h11).
- **Clamping**: Ensure no tank level drops below zero (framework constraints).

## Execution Checklist
- **Current tank levels**: [9, 2, 5, 4]
- **Active valve**: V2 (B/C)
- **Comparison**: LOW (B < C)
- **Apply effect**: B = 2-1=1, C = 5+1=6
- **Final levels**: [9, 1, 6, 4]

## Cautions
- Only apply valve effects to connected tanks (B/C for V2).
- Verify comparison is based on pre-activation levels.
- Clamp values to zero if negative (though not needed here).
- Use this framework for all valve comparisons (HIGH, EQUAL, LOW).