# Valve-Driven Tank Adjustment via Comparative Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict how opening a valve affects four interconnected tanks by applying comparison-based adjustments to connected tanks and propagating changes to all tanks simultaneously.

## Possible Strategies
1. Identify the valve's connected tanks (V3 connects C and D).
2. Compare levels of connected tanks (C=10 vs D=2 → HIGH).
3. Apply V3's fixed adjustment pattern for HIGH comparison (left tank increases by 1).
4. Calculate new levels with overflow prevention.

## Retrieved Lessons
- **Valve Adjustment Rules:** For V3's HIGH comparison, the left tank (C) increases by 1, while the right tank (D) remains unchanged. This aligns with observed examples where opening V3 with HIGH (C > D) results in C increasing.
- **Clamping Mechanism:** Ensure all tank levels remain non-negative after adjustments. If any level drops below zero, set it to zero.

## Execution Checklist
- **Step 1:** Confirm the valve (V3) connects tanks C and D.
- **Step 2:** Compare C (10) and D (2). Since C > D, the comparison is HIGH.
- **Step 3:** Apply V3's HIGH adjustment: increase C by 1 (10 → 11), D remains unchanged (2).
- **Step 4:** Verify all levels are non-negative. No clamping needed as no values drop below zero.

## Cautions
- Assumes fixed adjustment patterns for valves; requires accurate initial comparison assessment.
- Avoid applying rules from other valves (V1/V2) as they are not relevant here.
- Ensure no other tanks are affected beyond the connected pair (C and D).

Current observations and environment feedback always override this skill.