# Valve Comparison Effects

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts how opening a valve affects four tanks (A, B, C, D) based on comparisons between connected tanks, applying simultaneous adjustments and ensuring non-negative levels.

## Possible Strategies
1. Verify valve assignment to tanks (V1 connects A-B, V2 connects B-C, V3 connects C-D)
2. Confirm comparison status between assigned tanks (A-B for V1)
3. Apply valve's fixed change pattern for the comparison case (LOW: A+1, B-1)
4. Calculate new levels with zero-bound enforcement (clamp to 0 if negative)

## Retrieved Lessons
- Use comparison results to determine valve-induced changes with simultaneous tank adjustments and zero-bound constraints
- Only the specified valve is active; others remain unchanged
- Adjustments are deterministic per comparison
- Zero is the minimum allowed level; negative values are set to zero
- Applies only to the connected tanks of the opened valve

## Execution Checklist
- Verify valve assignment (V1 = A-B)
- Confirm comparison status (A=2, B=5 → LOW)
- Apply adjustments: A+1=3, B-1=4
- Maintain C=7, D=5 (unaffected by V1)
- Clamp values (all ≥0)

## Cautions
- Ensure correct valve assignment mapping
- Properly handle zero-bound constraints
- Apply all changes simultaneously
- Do not modify tanks disconnected from the opened valve

Current observations and environment feedback always override this skill.