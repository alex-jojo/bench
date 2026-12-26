# Valve V3 Low Comparison Effect Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3 with a LOW comparison between tanks C and D.

## Possible Strategies
1. Identify the valve (V3) and the comparison (LOW) between tanks C and D.
2. Apply the effect of V3 based on the comparison: decrease tank C by 1.
3. Clamp all tank levels to ≥0 if negative.

## Retrieved Lessons
- **state-prediction-tk02-h14**: V3 decreases C by 1 when C < D (LOW).
- **valve-comparison-pattern**: Valve effects are determined by comparing assigned tanks and applying specific changes based on the comparison result.

## Execution Checklist
- **Check comparison**: Confirm C < D (LOW) for V3.
- **Apply effect**: Decrease tank C by 1.
- **Clamp values**: Set any negative tank levels to 0.
- **Output result**: Return the updated [A, B, C, D] levels.

## Cautions
- Ensure the comparison is strictly between tanks C and D.
- Only apply the effect to tanks controlled by V3 (C and D).
- Clamp negative values to 0 after applying changes.
- This skill assumes the comparison is LOW and V3 is the active valve. Adjust if the comparison or valve differs.

Current observations and environment feedback always override this skill.