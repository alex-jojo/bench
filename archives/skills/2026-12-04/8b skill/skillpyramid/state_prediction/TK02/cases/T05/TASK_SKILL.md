# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve, applying comparison-based adjustments to connected tanks and propagating changes simultaneously.

## Possible Strategies
1. Confirm the valve's tank connections (V2 connects B and C)
2. Compare the current levels of B and C to determine the comparison state (LOW, EQUAL, or HIGH)
3. Apply the fixed adjustment rules for the specified comparison state
4. Simultaneously update all four tanks with the adjustments
5. Clamp any tank level below zero to zero

## Retrieved Lessons
- **Valve V2 (B-C) LOW Adjustment**: When B < C (LOW), B increases by 1 while C remains unchanged (from state-prediction-tk02-h06)
- **Zero Bound Enforcement**: All tank levels must be clamped to zero if negative after adjustments (from valve-comparison-adjustment-pattern)
- **Isolated Valve Effects**: Only the specified valve's connected tanks are modified; other tanks remain unchanged (from state-prediction-tk02-h19)

## Execution Checklist
- **Initial Comparison**: Verify B=1 < C=5 confirms LOW state
- **Adjustment Application**: Increase B by 1 (1 → 2), leave C unchanged (5 → 5)
- **Final Levels**: A=1 (unchanged), B=2 (adjusted), C=5 (unchanged), D=4 (unchanged)
- **Zero Check**: All levels are ≥0, no clamping required

## Cautions
- Assumes the comparison state is accurately determined before valve activation
- Does not account for unobserved interactions between non-connected tanks
- Requires confirmation that no other valves are activated during this operation

Current observations and environment feedback always override this skill.