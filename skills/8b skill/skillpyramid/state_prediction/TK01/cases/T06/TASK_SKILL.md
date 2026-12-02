# Valve Effect Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank level changes when a valve opens by applying comparison-based adjustment rules to connected tanks, ensuring simultaneous updates and non-negative values.

## Possible Strategies
1. Identify the valve (V2) and its connected tanks (B and C)
2. Compare B (8) and C (3) levels to determine HIGH comparison
3. Apply V2's HIGH adjustment: increase left tank (B) by 1
4. Maintain other tanks (A and D) at their original levels
5. Clamp values to ensure no tank level drops below zero

## Retrieved Lessons
- Use standardized comparison-based adjustments from valve-comparison-adjustment skill
- Apply valve-specific rules for V2 when comparison type matches
- Ensure adjustments apply simultaneously to connected tanks
- Maintain non-negative tank levels through clamping

## Execution Checklist
- Verify V2 connects tanks B and C
- Confirm B=8 > C=3 for HIGH comparison
- Increase B by 1 (8 → 9)
- Keep C unchanged (3 → 3)
- Maintain A=4 and D=7
- Ensure all values are non-negative

## Cautions
- Assumes predefined adjustment rules for HIGH comparisons
- Requires accurate initial level comparison
- Only applies to specified valve (V2) with no interference from other valves
- Clamping ensures no negative values

Current observations and environment feedback always override this skill.