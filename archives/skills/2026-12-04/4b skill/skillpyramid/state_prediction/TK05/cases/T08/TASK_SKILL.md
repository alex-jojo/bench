# Valve Effects Prediction for V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3, based on the comparison between tanks C and D.

## Possible Strategies
1. **Identify Valve and Assigned Tanks**: Valve V3 is connected to tanks C and D.
2. **Compare Assigned Tanks**: Determine the comparison (HIGH, EQUAL, or LOW) between tanks C and D.
3. **Apply Predefined Effect**: Use the comparison result to trigger the valve's predefined effect.
4. **Clamp Values**: Ensure all tank levels remain non-negative after changes.

## Retrieved Lessons
- **Valve V3 (C & D)**: When the comparison is **LOW (C < D)**, **C increases by 1** and **D increases by 1** (from `valve-effects-comparison-based` and `state-prediction-tk05-h07`).
- **Clamping**: If any tank level becomes negative after changes, set it to zero.

## Execution Checklist
- **Check Comparison**: Verify that the comparison between C and D is LOW.
- **Apply V3 Effect**: Increase C by 1 and D by 1.
- **Update Tank Levels**: Adjust all four tanks simultaneously.
- **Validate Non-Negativity**: Ensure no tank level is negative; clamp to zero if necessary.

## Cautions
- Assumes the effect of V3 when comparison is LOW is C+1 and D+1, as per `valve-effects-comparison-based` and `state-prediction-tk05-h07`.
- If environment behavior differs, adjust the effect rules accordingly.
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.