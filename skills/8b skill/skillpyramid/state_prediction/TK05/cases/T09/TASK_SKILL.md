# Valve Effect Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on the comparison between connected tanks and predefined adjustment rules.

## Possible Strategies
1. **Identify Valve and Connection**: Determine the valve (V3) and its connected tanks (C and D).
2. **Compare Tanks**: Check the comparison result (EQUAL) between C and D.
3. **Apply Adjustment Rules**: Use the predefined rules for V3's EQUAL comparison case.
4. **Simultaneous Changes**: Update all affected tanks' levels simultaneously.
5. **Clamp to Zero**: Ensure no tank level drops below zero.

## Retrieved Lessons
- **Valve V3 (C and D)**: 
  - **LOW (C < D)**: C and D each increase by 1.
  - **EQUAL (C = D)**: No explicit rule is provided in retrieved skills, but the problem states each valve has fixed changes for all comparison cases. Assuming no change for EQUAL based on lack of evidence.
  - **HIGH (C > D)**: No explicit rule is provided in retrieved skills.

## Execution Checklist
- **Valve Action**: V3
- **Comparison**: EQUAL (C = D)
- **Adjustment**: No change (assumed based on lack of explicit rules for EQUAL)
- **Simultaneous Changes**: Apply adjustments to C and D.
- **Clamp to Zero**: Ensure all levels are non-negative.

## Cautions
- **Unresolved Cases**: The EQUAL comparison for V3 is untested in retrieved skills. This prediction assumes no change, which may not align with hidden rules.
- **Zero Clamping**: Verify all levels are non-negative after adjustments.
- **Valve Specificity**: Only V3's rules are applied; other valves remain inactive.

Current observations and environment feedback always override this skill.