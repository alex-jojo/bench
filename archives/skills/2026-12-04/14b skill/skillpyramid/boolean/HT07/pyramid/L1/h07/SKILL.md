---
name: HT-ht07-h07
description: |
  **Provisional Skill for Instance H07** with shared fallback reference
---

# Provisional Skill for Instance H07

## Purpose
Select Yunbo Hotel when condition c (three consecutive nights) is true, or fall back to Qinglan Hotel via shared default-hotel-selection when all three conditions a, b, c are false.

## When to Use
Triggered when evaluating hotel selection for a business trip itinerary where condition c (three consecutive nights) is true or all three conditions a, b, c are false.

## Inputs / Expected Context
- Evaluation status of conditions a, b, and c
- Task context including meeting times, travel modes, and group size
- Hotel selection process in the ordered condition evaluation sequence

## Workflow
1. Check if condition c (three consecutive nights) is true:
   - If true, select **Yunbo Hotel**.
2. If condition c is false:
   - Check if conditions a (early meeting) and b (train arrival) are also false.
   - If all three conditions a, b, c are false, [reuse skill: default-hotel-selection | when: conditions a, b, c false | provides: Qinglan Hotel selection].
   - If any of a or b are true, evaluate other conditions (e.g., e or f) or proceed with alternative rules.

## Verification
- Confirm condition c is explicitly false before evaluating fallback.
- Verify all three conditions a, b, c are false before applying the default-hotel-selection rule.

## Constraints / Guardrails
- Only applies when condition c is false.
- Does not override conditions d, e, or f if they are true.
- Requires explicit confirmation that no other conditions have been met.

## Output
- **Yunbo Hotel** if condition c is true.
- **Qinglan Hotel** via default-hotel-selection when all three conditions a, b, c are false.
