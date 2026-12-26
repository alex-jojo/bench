# Valve Equal Adjustment Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve (V2) when the connected tanks (B and C) are equal, applying predefined adjustment rules for the EQUAL comparison state.

## Possible Strategies
1. Verify the comparison state between connected tanks (B and C) before the valve opens.
2. Retrieve predefined adjustment rules for V2 when the comparison is EQUAL.
3. Calculate new levels with simultaneous changes to connected tanks.
4. Enforce non-negative levels by clamping below-zero values.

## Retrieved Lessons
- **valve-comparison-adjustment**: For EQUAL comparisons, increase the right tank (C) by 1 when V2 is opened.
- **state-prediction-tk01-h16**: Standardized adjustment for V2 (B and C) with EQUAL comparison increases the right tank (C) by 1.
- **state-prediction-tk01-h11**: Retains unresolved V2 behavior but aligns with the EQUAL rule of increasing the right tank.

## Execution Checklist
- **Verify comparison**: Confirm B and C are equal (4 and 4).
- **Apply adjustment**: Increase C by 1 (from 4 to 5).
- **Clamp values**: Ensure all levels remain non-negative (no changes needed here).
- **Output result**: Final levels [7, 4, 5, 6].

## Cautions
- Assumes predefined adjustment rules for V2's EQUAL case.
- Requires exact comparison state verification before applying changes.
- No other valves are active; only V2's adjustment is applied.

Current observations and environment feedback always override this skill.