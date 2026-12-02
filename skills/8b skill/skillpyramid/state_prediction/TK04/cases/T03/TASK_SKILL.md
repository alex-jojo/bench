# Valve Comparison Effects

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts how opening a valve affects four tanks (A, B, C, D) based on comparisons between connected tanks, applying simultaneous adjustments and ensuring non-negative levels.

## Possible Strategies
1. Identify the valve's connected tanks (V3 connects C and D)
2. Compare levels of connected tanks (C vs D) using before-state values
3. Apply valve's fixed change pattern for HIGH comparison state:
   - Left tank (C) decreases by 1
   - Right tank (D) increases by 1
4. Enforce minimum zero level constraint for all tanks

## Retrieved Lessons
- Use comparison result to determine valve's effect, apply simultaneous adjustments, and handle zero-bound constraints as described in valve-comparison-effects.

## Execution Checklist
- Verify valve V3 connects tanks C and D
- Confirm initial levels [2, 3, 6, 3] show C (6) > D (3) = HIGH comparison
- Apply adjustments: C = 6-1=5, D = 3+1=4
- Maintain A and B at their original values [2, 3]
- Ensure all values remain non-negative (no clamping needed)

## Cautions
- Ensure correct tank comparison (C vs D for V3)
- Verify all level changes occur simultaneously
- Apply zero-bound after all adjustments
- Only V3 is active; V1 and V2 have no effect

Current observations and environment feedback always override this skill.