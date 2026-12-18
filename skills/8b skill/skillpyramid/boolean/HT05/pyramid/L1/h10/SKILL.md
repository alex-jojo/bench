---
name: HT-ht05-h10
description: |
  Selects Hechuan Hotel when condition c (three consecutive nights) is true, using the shared condition evaluation process.
---

# HT-ht05-h10: Hechuan Hotel Selection

## Purpose
Selects Hechuan Hotel when the booking covers at least three consecutive nights, leveraging the shared condition evaluation process.

## When to Use
When evaluating hotel selection for a trip where condition c ("three consecutive nights") is true.

## Inputs / Expected Context
- A business trip itinerary with conditions a-f evaluated via the shared process.
- A default hotel option (Qinglan Hotel) for fallback.

## Workflow
[reuse skill: condition-evaluation-process | when: conditions a-f are evaluated | provides: sequential condition checking]
1. Evaluate conditions a-f in sequence using the shared process.
2. If **c** is true, select **Hechuan Hotel**.
3. If **c** is false but **d** is true, select the default (Qinglan Hotel).
4. Otherwise, follow the shared process's default behavior.

## Verification
Confirm that **Hechuan Hotel** is selected when **c** is true. Validate that the default applies only when **c** is false and no higher-priority condition is met.

## Constraints / Guardrails
- Must use the shared condition-evaluation-process for sequential checking.
- **Hechuan Hotel** is only valid when **c** is true and overrides other conditions.
- The default (Qinglan Hotel) applies only if **c** is false and no higher-priority condition is met.
