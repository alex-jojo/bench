# Tank Level Prediction After Valve Activation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve (V1, V2, or V3) based on tank comparisons and fixed adjustment rules.

## Possible Strategies
1. Identify the valve's connected tanks (V1: A-B)
2. Compare the connected tanks (EQUAL: A == B)
3. Apply fixed adjustment rules for V1 when comparison is EQUAL
4. Ensure all tank levels remain non-negative

## Retrieved Lessons
- **adjust-left-tank-by-comparison**: Adjusts the left tank of a connected pair based on comparison (HIGH: -1, EQUAL: 0, LOW: +1)
- **state-prediction-tk12-h16**: For V1 opened with EQUAL comparison, no changes occur to tanks A or B
- **state-prediction-tk12-h04**: Only the left tank of the connected pair is adjusted, right tank remains unchanged

## Execution Checklist
- **Verify valve**: Confirm action is V1 (connected to A-B)
- **Check comparison**: Confirm comparison is EQUAL (A == B)
- **Apply adjustment**: 
  - For EQUAL: No change to A or B
  - Clamp all levels ≥0 (already satisfied)
- **Final levels**: [A, B, C, D] = [3, 3, 4, 3]

## Cautions
- Assumes correct adjustment rules for valve-comparison pairs
- No cascading effects beyond the connected pair
- Levels cannot drop below zero

Current observations and environment feedback always override this skill.