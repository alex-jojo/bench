# Valve-Effect Prediction (TK02)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve, based on comparison-driven adjustment rules between connected tanks.

## Possible Strategies
1. **Identify the valve's connected tanks** (V2 connects B and C).
2. **Verify the comparison status** between B and C (EQUAL in this case).
3. **Apply the fixed adjustment pattern** for V2's EQUAL comparison: increase the left tank (B) by 1, leave the right tank (C) unchanged.
4. **Simultaneously update all four tanks** with the adjustments.
5. **Clamp tank levels to zero** if any level drops below zero.

## Retrieved Lessons
- **Valve-Driven Tank Adjustment via Comparative Analysis**: Applies comparison-based adjustments to connected tanks and propagates changes to all tanks simultaneously.
- **Valve Behavior Based on Tank Comparison**: For V2 (B-C), EQUAL comparison results in B increasing by 1, C unchanged.
- **Valve Effects Based on Comparison and Tank Interactions**: Confirms that adjustments for V2's EQUAL case increase B by 1 while leaving C unchanged.

## Execution Checklist
- **Check Valve Assignment**: Confirm V2 connects B and C.
- **Verify Comparison**: Ensure B and C are equal (2 and 2 in this case).
- **Apply Adjustment**: Increase B by 1 (from 2 to 3), leave C unchanged (remains 2).
- **Update All Tanks**: A remains 9, D remains 1.
- **Clamp Levels**: All levels are non-negative, so no clamping needed.

## Cautions
- Assumes fixed adjustment rules for valves; requires explicit comparison status verification before applying changes.
- Conflicts in retrieved skills about EQUAL case behavior resolved by prioritizing general adjustment patterns over specific exceptions.
- No indirect effects on non-connected tanks (A and D remain unchanged).

Current observations and environment feedback always override this skill.