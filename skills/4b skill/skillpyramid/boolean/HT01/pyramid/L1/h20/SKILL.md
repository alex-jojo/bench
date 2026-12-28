---
name: HT-ht01-h20
description: |
  Select Hechuan Hotel when condition c (three consecutive nights) is true, unless condition b (train arrival) applies, in which case Yunbo Hotel is selected.
---

# Hotel Selection Based on Night Count

## Purpose
Select Hechuan Hotel when condition c (three consecutive nights) is true, unless condition b (train arrival) applies, in which case Yunbo Hotel is selected.

## When to Use
When condition c (three consecutive nights) is true, unless condition b (train arrival) is also true.

## Inputs / Expected Context
- Condition b: true (train arrival) or false
- Condition c: true (three consecutive nights) or false
- Other conditions (a, d, e, f) are irrelevant in this case.

## Workflow
[reuse skill: select-yunbo-on-train | when: condition b is true | provides: Yunbo Hotel]
[reuse skill: HT-ht01-h03 | when: condition c is true | provides: Hechuan Hotel]

## Verification
Confirm that condition b or c is true and the corresponding hotel is selected.

## Constraints / Guardrails
- Only applies when condition c is true and condition b is false.
- Overrides other conditions (a, d, e, f) if they are false.
- Assumes no conflicting rules from other conditions.

## Output
Hechuan Hotel (if condition c is true and condition b is false) or Yunbo Hotel (if condition b is true)
