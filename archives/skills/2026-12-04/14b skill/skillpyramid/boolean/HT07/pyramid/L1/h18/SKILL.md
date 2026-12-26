---
name: HT-ht07-h18
description: |
  **Skill Induction for Instance H18** with default fallback
---

# Hotel Selection for Instance H18

## Purpose
Determine the correct hotel selection when conditions a (early meeting) and d (late arrival) are both true, with fallback to default logic.

## When to Use
Triggered when:
- Condition **a** is true (early meeting on morning after check-in)
- Condition **d** is true (arrival at or after 22:00 on check-in date)
- Conditions **c** (3-night stay), **e** (first visit), and **f** (multiple travelers) are all false

## Inputs / Expected Context
- Evaluation status of conditions a, d, c, e, and f
- Hotel selection process has reached the fallback stage after evaluating higher-priority conditions

## Workflow
1. Confirm that **a** (early meeting) and **d** (late arrival) are both true
2. Verify that **c** (3-night stay), **e** (first visit), and **f** (multiple travelers) are all false
3. [reuse skill: default-hotel-selection | when: all three ordered conditions (a, b, c) are false | provides: Qinglan Hotel fallback]
4. Select Qinglan Hotel as the default option when no higher-priority conditions are met

## Verification
Check that conditions **a** and **d** are explicitly true while **c**, **e**, and **f** are false before applying the default fallback rule.

## Constraints / Guardrails
- Only applies when **a** and **d** are both true and **c**, **e**, **f** are false
- Does not override conditions **b** (train arrival) if evaluated earlier in the sequence
- Requires explicit confirmation that no higher-priority conditions (b, c, e, f) have been met

## Output
Qinglan Hotel selection as the fallback option when conditions a and d are true but no higher-priority rules apply
