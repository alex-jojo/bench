# Valve State Adjustment Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve by applying comparison-based adjustment rules to connected tanks, ensuring non-negative levels.

## Possible Strategies
1. Identify the valve's connected tanks (B and C for V2)
2. Compare levels of connected tanks (B=6 vs C=5 → HIGH)
3. Apply predefined adjustment rules for V2 when comparison is HIGH
4. Enforce non-negative levels (zero floor)

## Retrieved Lessons
- Use standardized comparison-based adjustment logic from valve-comparison-adjustment for HIGH/EQUAL/LOW states
- Only apply adjustments for the specified valve (V2 in this case)
- Ensure simultaneous adjustments to connected tanks (B and C)
- Clamp values to ensure no tank level drops below zero

## Execution Checklist
- Verify valve V2 connects tanks B and C
- Confirm initial levels: B=6, C=5
- Determine comparison state: HIGH (B > C)
- Apply adjustment for HIGH: increase left tank (B) by 1
- Calculate new levels: B=6+1=7, C=5 (no change)
- Clamp values to ensure non-negative (all values already valid)
- Output final levels: [2, 7, 5, 9]

## Cautions
- Assumes fixed adjustment rules per valve/comparison state
- Requires exact comparison state evaluation before applying changes
- No other valves are active, so only V2's adjustment is applied
- Verify all tank levels are non-negative after adjustments

Current observations and environment feedback always override this skill.