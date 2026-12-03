# Valve Adjustment Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on the comparison between connected tanks and predefined adjustment rules.

## Possible Strategies
1. Verify the initial comparison state between the two tanks connected by the specified valve
2. Apply the valve-specific adjustment rules for the observed comparison type (HIGH/EQUAL/LOW)
3. Calculate new levels with simultaneous updates and zero constraints

## Retrieved Lessons
- **tank-comparison-adjustment**: Standardized rules for adjusting tanks based on comparison (HIGH/EQUAL/LOW) between connected tanks
- **state-prediction-tk10-h19**: Valve impact rules with comparison adjustment logic
- **state-prediction-tk10-h06**: Trigger comparison adjustment for valve effects using shared logic

## Execution Checklist
1. **Verify Comparison**: Confirm the comparison type (HIGH/EQUAL/LOW) between connected tanks:
   - For V1 (A-B): A=8, B=8 → EQUAL
2. **Apply Adjustment**: Use V1's rule for EQUAL comparison:
   - **V1 (A-B)**: EQUAL → No change
3. **Calculate New Levels**: 
   - A: 8 + 0 = 8
   - B: 8 + 0 = 8
   - C: 4 + 0 = 4
   - D: 4 + 0 = 4
4. **Clamp Values**: All values are ≥0, no clamping needed

## Cautions
- Assumes valve adjustment rules are defined for all comparison states
- Requires exact comparison terminology matching (HIGH/EQUAL/LOW)
- Only the specified valve is active; others remain unchanged

Current observations and environment feedback always override this skill.