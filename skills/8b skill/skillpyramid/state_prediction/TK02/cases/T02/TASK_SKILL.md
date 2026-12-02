# Valve-Driven Tank Adjustment via Comparative Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict how opening a valve affects four interconnected tanks by applying comparison-based adjustments to connected tanks and propagating changes to all tanks simultaneously.

## Possible Strategies
1. Identify the valve's connected tanks (V2 connects B and C).
2. Verify the comparison state between connected tanks (EQUAL).
3. Apply pre-defined level adjustments for EQUAL comparison with V2: increase left tank (B) by 1, right tank (C) unchanged.
4. Calculate new levels for all tanks with zero-floor enforcement.

## Retrieved Lessons
- **Valve V2 (B & C) EQUAL Adjustment**: When B and C are equal, the left tank (B) increases by 1, while the right tank (C) remains unchanged. This is derived from the general adjustment framework and confirmed by multiple trajectories.
- **Zero Floor Enforcement**: If any level drops below zero after adjustments, set it to zero. This is implicitly handled in all adjustment rules.

## Execution Checklist
- **Input Validation**: Confirm the current levels [6, 4, 4, 1] and valve V2.
- **Comparison Check**: Verify B (4) and C (4) are equal.
- **Adjustment Application**: Increase B by 1 (4 → 5), leave C unchanged (4 → 4).
- **Final Levels**: A remains 6, B becomes 5, C remains 4, D remains 1. Clamp all values to zero if necessary (not needed here).

## Cautions
- Assumes pre-defined adjustment rules for EQUAL comparisons; no direct interaction between non-connected tanks.
- No evidence for untested cases (e.g., HIGH/LOW comparisons for V2).
Current observations and environment feedback always override this skill.