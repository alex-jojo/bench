# Valve Comparison Effects

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts how opening a valve affects four tanks (A, B, C, D) based on comparisons between connected tanks, applying simultaneous adjustments and ensuring non-negative levels.

## Possible Strategies
1. Confirm valve assignment to tanks (V3 connects C and D)
2. Evaluate pre-action comparison state (EQUAL between C=4 and D=4)
3. Apply adjustments for EQUAL comparison: both tanks increase by 1
4. Simultaneously update C and D to 5 and 5
5. Verify zero-bound constraints (no negative levels)

## Retrieved Lessons
- When comparison is EQUAL, both connected tanks increase by 1
- Adjustments apply simultaneously to all connected tanks
- Zero-bound constraint ensures no negative levels

## Execution Checklist
- Verify valve V3 connects tanks C and D
- Confirm initial levels C=4 and D=4 (EQUAL comparison)
- Increase C by 1 (4→5) and D by 1 (4→5)
- Maintain A=9 and B=5 unchanged
- Ensure all levels remain non-negative

## Cautions
- Ensure comparison is evaluated between correct tanks (C and D)
- Verify all connected tanks receive simultaneous adjustments
- Apply zero-bound constraint to all tanks

Current observations and environment feedback always override this skill.