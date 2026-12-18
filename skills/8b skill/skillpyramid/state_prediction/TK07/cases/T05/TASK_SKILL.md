# Predict Water Levels After Valve Operation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve (V2) with a given comparison case (HIGH).

## Possible Strategies
1. **Identify Valve and Comparison Case**: Confirm the valve is V2 and compare B vs C levels.
2. **Retrieve Delta Vector**: Use the predefined delta for V2-HIGH case.
3. **Apply Delta Simultaneously**: Update all four tanks with the delta vector and clamp values to zero.

## Retrieved Lessons
- **Valve V2 (B-C) HIGH Case**: Delta vector is [0, 0, -1, 0] (from state-prediction-tk07-h04 and state-prediction-tk07-h12).
- **Delta Application**: All four tanks are updated simultaneously, even if the valve connects only two tanks.
- **Clamping**: Ensure no tank level drops below zero after applying the delta.

## Execution Checklist
1. **Confirm Valve**: Ensure the action is V2.
2. **Compare B and C**: Check if B > C (HIGH) using initial levels [6, 8, 7, 2].
3. **Apply Delta Vector**: Use [0, 0, -1, 0] for V2-HIGH.
4. **Calculate New Levels**:
   - A: 6 + 0 = 6
   - B: 8 + 0 = 8
   - C: 7 + (-1) = 6
   - D: 2 + 0 = 2
5. **Clamp Values**: All values are non-negative, so no changes needed.

## Cautions
- **Delta Vector Accuracy**: Ensure the delta for V2-HIGH is correctly [0, 0, -1, 0].
- **Comparison Timing**: Use the original before state for comparison, not updated values.
- **Clamping**: Verify all tank levels are non-negative after applying the delta.

Current observations and environment feedback always override this skill.