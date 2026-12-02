# Valve Activation Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a specified valve (V1, V2, or V3) using comparison-based adjustments between connected tanks.

## Possible Strategies
1. Identify the valve's connected tanks (V3 connects C and D)
2. Compare the current levels of connected tanks (C=3 vs D=8) to determine comparison state (LOW)
3. Apply V3's adjustment rules for LOW comparisons: decrease left tank (C) by 1, increase right tank (D) by 1
4. Clamp all tank levels to ensure non-negative values

## Retrieved Lessons
- Use standardized comparison adjustments from valve-comparison-adjustment for all valves
- V3 specifically affects tanks C and D with LOW/EQUAL/HIGH rules
- Only the specified valve's adjustments are applied

## Execution Checklist
- Verify valve V3 connects tanks C and D
- Confirm initial levels: C=3, D=8
- Determine comparison: 3 < 8 → LOW
- Apply adjustment: C=3-1=2, D=8+1=9
- Maintain A=6, B=4 (unaffected by V3)
- Ensure all levels ≥ 0

## Cautions
- Only apply adjustments for the specified valve
- Ensure simultaneous changes to connected tanks
- Clamp values to zero if negative
Current observations and environment feedback always override this skill.