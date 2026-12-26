# Valve Adjustment Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on pre-existing comparisons between connected tanks and fixed adjustment rules.

## Possible Strategies
1. **Identify Valve Connections**: Determine which tanks are connected to the specified valve (V1: A-B, V2: B-C, V3: C-D).
2. **Compare Tank Levels**: Use the provided comparison result (HIGH, EQUAL, LOW) to determine the adjustment rule for the valve.
3. **Apply Valve-Specific Rules**: 
   - **V2 (B-C) with HIGH**: Decrease tank B by 1.
4. **Simultaneous Updates**: Apply all adjustments at once, ensuring no tank level drops below zero.

## Retrieved Lessons
- **Valve Adjustment Rules**: 
  - **V2 (B-C) HIGH**: Decrease B by 1 (from `tank-comparison-adjustment`).
  - **No changes to other tanks** (from `state-prediction-tk10-h19`).
- **Clamping to Zero**: Ensure all levels remain non-negative (from `tank-comparison-adjustment`).

## Execution Checklist
- **Verify Valve Assignment**: Confirm V2 connects B and C.
- **Confirm Comparison**: Ensure the comparison is HIGH (B > C).
- **Apply Adjustment**: Decrease B by 1.
- **Check Constraints**: Ensure no tank levels are negative.

## Cautions
- **Simultaneous Changes**: Apply adjustments to all connected tanks at once.
- **Zero Clamping**: If any level drops below zero, set it to zero.
- **Valve Specificity**: Only the specified valve's rules apply; others remain unchanged.

Current observations and environment feedback always override this skill.