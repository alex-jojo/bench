# Valve Adjustment Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve, applying fixed adjustment rules based on the comparison between connected tanks.

## Possible Strategies
1. Identify the valve's connected tanks (V3 connects C and D)
2. Compare the levels of the connected tanks before the valve action
3. Apply the adjustment rule for the specified comparison (EQUAL in this case)
4. Clamp any negative values to zero

## Retrieved Lessons
- **tank-comparison-adjustment**: Valves have fixed adjustment rules for HIGH, EQUAL, and LOW comparisons. For V3 (C-D), EQUAL means no change.
- **state-prediction-tk10-h19**: V3's EQUAL comparison results in no adjustment to tanks C or D.
- **state-prediction-tk10-h01**: Only the specified valve is active; other valves remain unchanged.

## Execution Checklist
- **Verify Valve Connection**: Confirm V3 connects tanks C and D.
- **Check Comparison**: Ensure C (4) and D (4) are equal.
- **Apply Adjustment**: Since comparison is EQUAL, no changes to tanks C or D.
- **Clamp Values**: All levels are already non-negative, so no clamping needed.

## Cautions
- Assumes the fixed adjustment rules for V3 when comparison is EQUAL.
- Requires correct identification of valve connections (C-D for V3).
- No other valves are active, so only V3's adjustment is applied.

Current observations and environment feedback always override this skill.