# Valve Adjustment Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve, using deterministic adjustments based on pre-operation comparisons.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B)
2. Compare the levels of assigned tanks before the valve operation
3. Apply the fixed change pattern for the specified comparison (HIGH/EQUAL/LOW)
4. Simultaneously update all affected tank levels
5. Enforce minimum zero value for all tanks

## Retrieved Lessons
- **Valve V1 (A-B) HIGH comparison**: A increases by 1, B remains unchanged (confirmed by multiple trajectories)
- **Simultaneous adjustments**: All changes occur at the same time for connected tanks
- **Zero-floor enforcement**: Any tank level below zero is set to zero
- **Exclusive valve operation**: Only the specified valve is active; others remain inactive

## Execution Checklist
- **Verify valve assignment**: V1 connects tanks A and B
- **Confirm comparison**: A=6, B=2 → HIGH (A > B)
- **Apply V1 HIGH rule**: A increases by 1 (6→7), B remains unchanged (2→2)
- **Maintain other tanks**: C=8, D=9 remain unchanged as V2/V3 are inactive
- **Check for negative values**: All levels are positive, no clamping needed

## Cautions
- Ensure the comparison is evaluated before any adjustments
- All changes must occur simultaneously
- Zero-floor enforcement is critical for accurate prediction
- Only apply rules for resolved comparison cases (HIGH/LOW/EQUAL)

Current observations and environment feedback always override this skill.