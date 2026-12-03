# Valve Impact Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on predefined comparison adjustment rules.

## Possible Strategies
1. Determine the comparison type (HIGH/EQUAL/LOW) between the two tanks connected by the valve
2. Apply the valve-specific adjustment rule for the comparison type
3. Simultaneously update all tank levels with zero-flooring constraint

## Retrieved Lessons
- **Valve V1 (A-B)**: 
  - HIGH (A > B): Increase A by 1
  - LOW (A < B): Increase B by 1
  - EQUAL: No change
- **Valve V2 (B-C)**: 
  - HIGH (B > C): Decrease B by 1
  - LOW (B < C): Decrease C by 1
  - EQUAL: No change
- **Valve V3 (C-D)**: 
  - HIGH (C > D): Decrease C by 1
  - LOW (C < D): Increase D by 1
  - EQUAL: No change

## Execution Checklist
1. **Verify Comparison**: Confirm A (8) > B (6) = HIGH
2. **Apply V1 Rule**: Increase A by 1 → A = 8 + 1 = 9
3. **Maintain Other Tanks**: B, C, D remain unchanged
4. **Clamp Values**: All values are ≥0, no adjustments needed

## Cautions
- Only V1 is active; V2/V3 have no effect
- Ensure comparison is based on original levels before adjustment
- Verify no unintended interactions between tanks

Current observations and environment feedback always override this skill.