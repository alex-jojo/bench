# Valve-Driven Tank Adjustment via Comparative Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict how opening a valve affects four interconnected tanks by applying comparison-based adjustments to connected tanks and propagating changes to all tanks simultaneously.

## Possible Strategies
1. Compare connected tanks (A-B for V1, B-C for V2, C-D for V3) using before-values.
2. Apply valve-specific adjustment rules based on the comparison:
   - For **HIGH**: Adjust the right tank up, left tank unchanged.
   - For **EQUAL**: Adjust the left tank up, right tank unchanged.
   - For **LOW**: Adjust the left tank up, right tank unchanged.
3. Simultaneously update all four tanks with the adjustments.
4. Clamp tank levels to zero if any level drops below zero.

## Retrieved Lessons
- **Valve V1 (A-B)**: When comparison is HIGH (A > B), increase B by 1. This aligns with observed patterns where opening V1 with HIGH increases B.
- **Valve V2 (B-C)**: When comparison is HIGH (B > C), increase C by 1. This is derived from state-prediction-tk02-h06.
- **Valve V3 (C-D)**: When comparison is HIGH (C > D), increase D by 1. This follows the same logic as V1 and V2.

## Execution Checklist
- **Compare tanks**: For V1, compare A (9) and B (4). Since 9 > 4, the comparison is HIGH.
- **Apply adjustment**: For HIGH comparison with V1, increase B by 1. A remains unchanged.
- **Update all tanks**: Only A and B are affected by V1. C and D remain unchanged.
- **Clamp values**: All levels are non-negative, so no clamping is needed.

## Cautions
- Assumes fixed adjustment patterns per comparison state.
- Requires simultaneous level updates.
- Clamps negative values to zero if necessary.

Current observations and environment feedback always override this skill.