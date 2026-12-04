---
name: HT-ht08-h08
description: |
  **Skill for Future Cases** with reusable condition checks
---

# Skill for Future Cases
## Purpose
Select **Hechuan Hotel** when the lead guest arrives by train, has an early meeting after check-in, and has a three-night stay.

## When to Use
When conditions a (early meeting), b (train arrival), and c (three-night stay) are all true.

## Inputs / Expected Context
- Scheduled check-in date and time
- Meeting start time on the morning after check-in
- Mode of intercity travel (train, flight, car, bus)
- Check-in and check-out dates
- Lead guest's travel history (for condition e)
- Total number of travelers (for condition f)

## Workflow
1. [reuse skill: atomic-condition-check | when: evaluate condition a | provides: condition a status]
   - Input: condition identifier "a", meeting start time
2. [reuse skill: atomic-condition-check | when: evaluate condition b | provides: condition b status]
   - Input: condition identifier "b", intercity travel mode
3. [reuse skill: atomic-condition-check | when: evaluate condition c | provides: condition c status]
   - Input: condition identifier "c", check-in/check-out dates
4. If all three checks (a, b, c) return true, select **Hechuan Hotel**.
5. If any condition is false, proceed to evaluate subsequent conditions or use the default.

## Verification
- Confirm the reuse of atomic-condition-check for conditions a, b, and c.
- Validate train arrival (condition b) and three-night stay (condition c) via atomic checks.
- Ensure the selection of Hechuan Hotel only when all three conditions are met.

## Constraints / Guardrails
- Requires accurate meeting time, travel mode, and booking duration data.
- Does not evaluate conditions d, e, or f in this rule.
- Assumes atomic-condition-check is available for evaluating individual conditions.

## Output
**Hechuan Hotel** if conditions a, b, and c are all true; otherwise, proceed to evaluate other conditions.
