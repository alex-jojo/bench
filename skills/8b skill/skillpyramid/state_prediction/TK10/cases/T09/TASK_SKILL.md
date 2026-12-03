# Valve Effect Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on predefined comparison and adjustment rules.

## Possible Strategies
1. Identify the valve being opened and its connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the levels of the connected tanks to determine the comparison type (HIGH, EQUAL, LOW)
3. Apply the valve-specific adjustment rules for the comparison type
4. Clamp any negative values to zero

## Retrieved Lessons
- **Valve V2 Adjustment Rules**: 
  - When comparison is HIGH (left tank > right tank): decrease the left tank (B) by 1
  - When comparison is LOW (left tank < right tank): decrease the right tank (C) by 1
  - When comparison is EQUAL: no change
- **Simultaneous Changes**: All adjustments occur at once, with clamping to zero for negative values
- **Isolation Constraint**: Only the specified valve affects its connected tanks; others remain unchanged

## Execution Checklist
1. **Valve Identification**: Confirm the valve being opened is V2 (connected to B and C)
2. **Comparison Check**: Verify B=7 and C=2 → B > C (HIGH)
3. **Apply Adjustment**: Decrease B by 1 → B=6
4. **Clamp Values**: All values remain non-negative
5. **Final Levels**: [A=8, B=6, C=2, D=0]

## Cautions
- Assumes the comparison is accurate based on initial levels
- No other valves are active, so only B is modified
- Clamping ensures no negative values

Current observations and environment feedback always override this skill.