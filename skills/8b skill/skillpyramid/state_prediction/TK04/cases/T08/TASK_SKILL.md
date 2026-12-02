# Valve Comparison Effects (EQUAL Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts how opening valve V2 affects four tanks (A, B, C, D) when connected tanks B and C are equal, applying simultaneous adjustments and ensuring non-negative levels.

## Possible Strategies
1. Verify B and C levels are equal (9 and 9)
2. Apply V2's EQUAL comparison changes to B and C (both increase by 1)
3. Ensure all level adjustments happen concurrently
4. Enforce minimum zero value for all tanks

## Retrieved Lessons
- valve-comparison-effects: Handles simultaneous adjustments and zero-bound constraints for valve operations
- EQUAL comparison: Both connected tanks (B and C) increase by 1 when levels are equal

## Execution Checklist
- Confirm B and C levels match (9 == 9)
- Apply +1 to B and +1 to C simultaneously
- Validate no negative values (all levels remain ≥ 0)
- Output updated levels [A, B, C, D] with adjustments

## Cautions
- Assumes correct comparison classification (EQUAL)
- Requires exact valve-specific change rules for EQUAL state
- Applies only to connected tanks of V2 (B and C)

Current observations and environment feedback always override this skill.