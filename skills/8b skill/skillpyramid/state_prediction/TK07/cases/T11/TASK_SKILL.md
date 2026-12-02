# Valve Effect Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts tank levels after opening a specified valve (V1-V3) using comparison-based adjustment rules and zero-clamping constraints.

## Possible Strategies
1. **Identify Valve and Comparison**: Determine the valve (V1, V2, or V3) and its comparison state (HIGH, EQUAL, LOW) between connected tanks.
2. **Apply Adjustment Rules**: Use predefined rules for the valve and comparison state to calculate level changes.
3. **Simultaneous Updates**: Apply all changes to all four tanks simultaneously.
4. **Zero-Clamping**: Ensure no tank level is below zero.

## Retrieved Lessons
- **Valve Adjustment Logic**: From `valve-adjustment-based-on-comparison`, apply specific changes based on the valve and comparison state.
- **Comparison State Handling**: From `state-prediction-tk07-h04`, ensure the comparison state matches the valve's connected tanks.
- **Zero-Clamping**: From `state-prediction-tk07-h07`, clamp all tank levels to zero if negative.

## Execution Checklist
1. **Verify Valve Assignment**: Confirm V1 connects tanks A and B.
2. **Confirm Comparison**: Check that the comparison is LOW (A < B).
3. **Apply V1 LOW Adjustment**: 
   - Tank A increases by 1.
   - Tank B decreases by 1.
   - Tanks C and D remain unchanged.
4. **Clamp Levels**: Ensure all tank levels are non-negative.
5. **Return Updated Levels**: Output the adjusted [A, B, C, D] levels.

## Cautions
- Assumes correct valve assignment (V1 connects A and B).
- Requires accurate initial comparison assessment.
- Handles zero-clamping for all tanks, even if not directly connected to the valve.

Current observations and environment feedback always override this skill.