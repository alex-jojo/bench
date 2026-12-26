# Valve Comparison Effects for V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts how opening valve V3 affects four tanks (A, B, C, D) based on the comparison between tanks C and D, applying simultaneous adjustments and ensuring non-negative levels.

## Possible Strategies
1. Verify the comparison between tanks C and D is EQUAL (as given).
2. Apply V3's fixed adjustment pattern for EQUAL comparison: both C and D increase by 1.
3. Simultaneously update tanks C and D.
4. Clamp values to zero if any tank's level drops below zero (not needed here).

## Retrieved Lessons
- valve-comparison-effects: Provides the fixed change patterns for valves based on tank comparisons. For V3 and EQUAL comparison, both C and D increase by 1.

## Execution Checklist
- Confirm initial levels [A, B, C, D] = [8, 1, 5, 5].
- Apply V3's EQUAL adjustment: C = 5 + 1 = 6, D = 5 + 1 = 6.
- Ensure A and B remain unchanged (8, 1).
- Validate all levels are non-negative (they are).

## Cautions
- Ensure simultaneous application of changes to C and D.
- Verify zero-bound constraint (no negative levels) after adjustments.
- Only V3 is active; other valves (V1, V2) remain unchanged.

Current observations and environment feedback always override this skill.