# Valve-Driven Tank Adjustment via Comparative Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict how opening a valve affects four interconnected tanks by applying comparison-based adjustments to connected tanks and propagating changes to all tanks simultaneously.

## Possible Strategies
1. Verify the comparison state between connected tanks (A-B for V1)
2. Apply valve's fixed adjustment pattern for LOW comparison
3. Calculate new levels for affected tanks
4. Ensure all levels remain non-negative

## Retrieved Lessons
- **Valve V1 (A-B) LOW adjustment**: When A < B, increase A by 1 (per state-prediction-tk02-h06 and h08)
- **Simultaneous updates**: All tanks are updated together (valve-comparison-adjustment-pattern)
- **Non-negative constraint**: Clamp levels to zero if negative (valve-comparison-adjustment-pattern)

## Execution Checklist
- **Verify comparison**: Confirm A (4) < B (8) for LOW condition
- **Adjust A**: Increase A by 1 (4 → 5)
- **Maintain B**: Keep B unchanged (8)
- **Preserve C/D**: No connection to V1, so C (5) and D (6) remain unchanged
- **Validate non-negative**: All levels are positive, no clamping needed

## Cautions
- Assumes fixed adjustment patterns per valve/comparison
- No indirect effects on non-connected tanks (C/D)
- Requires explicit rules for each valve/comparison case

Current observations and environment feedback always override this skill.