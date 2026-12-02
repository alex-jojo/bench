# Valve Comparison Level Adjustment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on the comparison between its connected tanks. Applies simultaneous adjustments according to fixed rules for each comparison type (HIGH, EQUAL, LOW).

## Possible Strategies
1. **Identify Valve and Connection**: Determine which valve is being opened and its connected tanks (e.g., V2 connects B and C).
2. **Confirm Comparison**: Use the provided comparison result (LOW, EQUAL, or HIGH) to determine how the connected tanks relate.
3. **Apply Valve-Specific Rules**: Use the fixed adjustment pattern for the valve and comparison type.
4. **Simultaneous Updates**: Adjust all affected tanks' levels at once.
5. **Clamp to Zero**: Ensure no tank's level drops below zero.

## Retrieved Lessons
- **Valve V2 (B and C)**: 
  - **LOW (B < C)**: 
    - Tank A increases by 1.
    - Tank C increases by 1.
    - Tanks B and D remain unchanged.
- **Clamping**: If any tank's level becomes negative, set it to zero.
- **Exclusive Valve Activation**: Only the specified valve's rules are applied; others remain inactive.

## Execution Checklist
- **Valve Assignment**: Confirm V2 connects tanks B and C.
- **Comparison Check**: Verify B=7 < C=10 (LOW).
- **Apply Adjustments**: 
  - A: 3 → 4 (+1)
  - C: 10 → 11 (+1)
  - B and D remain unchanged.
- **Clamp Levels**: All levels are non-negative, so no clamping needed.

## Cautions
- Assumes fixed rules for each valve-comparison pairing.
- No external factors affect adjustments.
- Only applies to the specified valve; others remain inactive.

Current observations and environment feedback always override this skill.