# Valve Comparison Effects for V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts how opening valve V3 affects four tanks (A, B, C, D) based on the comparison between tanks C and D, applying simultaneous adjustments and ensuring non-negative levels.

## Possible Strategies
1. Confirm the comparison status between tanks C and D (LOW in this case)
2. Apply V3's adjustment rules for LOW comparison: increase C by 1, decrease D by 1
3. Maintain A and B unchanged as they are not connected to V3
4. Clamp values to zero if any tank's level drops below zero (not needed here)

## Retrieved Lessons
- Use comparison results to determine valve-induced changes with simultaneous tank adjustments
- Apply zero-bound constraints (no negative levels)
- Only the specified valve (V3) affects connected tanks (C and D)

## Execution Checklist
- Verify initial levels: [8, 2, 2, 3]
- Confirm comparison between C (2) and D (3) is LOW (2 < 3)
- Apply adjustments: C increases by 1 (2 → 3), D decreases by 1 (3 → 2)
- Maintain A (8) and B (2) unchanged
- Validate final levels: [8, 2, 3, 2] (all values ≥ 0)

## Cautions
- Ensure correct identification of compared tanks (C vs D)
- Verify adjustments are applied simultaneously to both connected tanks
- Confirm no other valves are active (V1/V2 remain unchanged)
- Apply zero-bound constraints even if not explicitly mentioned in the observation

Current observations and environment feedback always override this skill.