# Valve V3 Equal Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3 when the comparison between tanks C and D is EQUAL.

## Possible Strategies
1. **Confirm the comparison state**: Verify that tanks C and D are equal (7 and 7 in this case).
2. **Apply V3's predefined effect**: Based on the EQUAL comparison, increase tank D by 1.
3. **Update tank levels**: Apply the change to tanks C and D simultaneously.
4. **Clamp values**: Ensure no tank level drops below zero.

## Retrieved Lessons
- **valve-driven-tank-state-prediction-framework**: The EQUAL comparison between connected tanks (C and D) triggers a fixed effect: increase the second tank (D) by 1.
- **state-prediction-tk01-h11**: For V3's EQUAL comparison, tank D increases by 1.
- **valve-driven-tank-state-prediction**: EQUAL comparisons result in increasing the second tank (D) by 1.

## Execution Checklist
- **Check comparison**: Confirm tanks C and D are equal (7 and 7).
- **Apply V3 effect**: Increase tank D by 1 (from 7 to 8), leave tank C unchanged (7).
- **Update levels**: Final levels are [A=5, B=3, C=7, D=8].
- **Verify clamping**: All values are non-negative, so no adjustments are needed.

## Cautions
- Ensure only valve V3 is activated; other valves (V1, V2) must remain inactive.
- The effect of V3 is strictly based on the comparison between tanks C and D before opening.
- Tank levels are clamped to zero if negative, but this case does not require it.
- This skill assumes the provided comparison (EQUAL) and starting levels are accurate.

Current observations and environment feedback always override this skill.