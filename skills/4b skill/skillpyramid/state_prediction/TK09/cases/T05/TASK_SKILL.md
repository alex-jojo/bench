# Valve Effect Prediction for V2 with HIGH Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V2 with a HIGH comparison between B and C.

## Possible Strategies
1. **Identify Valve and Comparison**: Confirm the valve (V2) and the comparison (B > C, HIGH).
2. **Apply Valve Effect**: Use the fixed four-tank change for V2 when B > C (HIGH).
3. **Calculate New Levels**: Adjust B and C based on the rule, clamp negative values to zero, and leave other tanks unchanged.

## Retrieved Lessons
- **V2 (B/C) HIGH effect**: B increases by 1, C decreases by 1 (confirmed in multiple steps, though some trajectory data shows inconsistencies).
- **Clamping**: Negative tank levels are set to zero.
- **No Cross-Valve Effects**: Only the specified valve (V2) affects tanks B and C; other valves are inactive.

## Execution Checklist
- **Check Comparison**: Confirm B > C (HIGH) before opening V2.
- **Apply V2 Effect**:
  - B: Increase by 1 (8 → 9).
  - C: Decrease by 1 (0 → -1 → 0).
- **Clamp Values**: Ensure all tanks are nonnegative.
- **Leave Other Tanks Unchanged**: A and D remain at their original values (8 and 9).

## Cautions
- **Inconsistent Trajectory Data**: Some steps show unexpected changes (e.g., D increasing when B < C), which may indicate errors or unaccounted rules. This skill assumes the main rule applies here.
- **Clamping**: Always clamp negative values to zero, even if the problem states "no upper limit" for tanks.
- **No Cross-Valve Interactions**: Only V2 is active; other valves do not affect tanks in this scenario.

Current observations and environment feedback always override this skill.