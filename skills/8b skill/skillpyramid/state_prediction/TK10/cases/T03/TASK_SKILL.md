# Valve Impact Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on pre-defined comparison-adjustment rules. 

## Possible Strategies
1. Identify the valve's connected tanks (V2 connects B and C)
2. Verify the initial comparison between connected tanks (EQUAL)
3. Apply the valve-specific adjustment for EQUAL comparison (no change)
4. Enforce minimum 0 for all tanks

## Retrieved Lessons
- **tank-comparison-adjustment**: For V2 (B-C), EQUAL comparison results in no change to tanks B and C.
- **state-prediction-tk10-h19**: Confirms V2 only affects B and C, with no unintended changes to other tanks.
- **state-prediction-tk10-h06**: Ensures no local logic overrides the shared adjustment mechanism.

## Execution Checklist
- Confirm valve V2 connects tanks B and C
- Verify initial levels: B=7, C=7 (EQUAL comparison)
- Apply no change to B and C (per V2's EQUAL rule)
- Maintain A=6 and D=6 (unaffected by V2)
- Clamp all levels to ≥0 (already satisfied)

## Cautions
- Assumes fixed adjustment rules for EQUAL comparisons
- Requires explicit valve connection mapping (V2: B-C)
- No unintended changes to tanks A or D

Current observations and environment feedback always override this skill.