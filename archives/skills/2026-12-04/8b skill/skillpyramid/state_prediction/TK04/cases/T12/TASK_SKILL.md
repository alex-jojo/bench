# Valve Comparison Effects

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts how opening a valve affects four tanks (A, B, C, D) based on comparisons between connected tanks, applying simultaneous adjustments and ensuring non-negative levels.

## Possible Strategies
1. Identify the valve's connected tanks (V2 connects B and C)
2. Confirm the comparison result (HIGH indicates B > C)
3. Apply adjustments: B decreases by 1, C increases by 1
4. Maintain A and D unchanged as they are not connected to V2
5. Clamp values to zero if any tank's level drops below zero (not needed here)

## Retrieved Lessons
- Use comparison results to determine simultaneous adjustments with zero-bound constraints
- Only the specified valve is active; others remain unchanged
- Adjustments are deterministic per comparison

## Execution Checklist
- Verify valve V2 connects tanks B and C
- Confirm initial levels [2, 8, 3, 5] show B (8) > C (3) - HIGH
- Apply adjustments: B = 8-1=7, C = 3+1=4
- Maintain A=2 and D=5 unchanged
- Output final levels [2, 7, 4, 5]

## Cautions
- Ensure correct tank pairing for each valve (V2 specifically affects B and C)
- Verify comparison logic matches the adjustment rules
- Apply all adjustments simultaneously
- Validate zero-bound constraints (no negative levels)

Current observations and environment feedback always override this skill.