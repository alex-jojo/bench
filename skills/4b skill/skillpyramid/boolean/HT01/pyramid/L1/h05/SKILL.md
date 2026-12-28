---
name: HT-ht01-h05
description: |
  Select hotel based on train arrival (condition b) or default when conditions are not met.
---

# Hotel Selection for Business Trip

## Purpose
Determine the appropriate hotel based on the lead guest's final intercity leg (condition b) or default when no conditions are met.

## When to Use
When the lead guest's final intercity leg is a train (condition b is true) or when none of the three conditions (a, b, c) are met.

## Inputs / Expected Context
- Condition b: true (train arrival)
- Other conditions (a, c, d, e, f): irrelevant in this case.

## Workflow
[reuse skill: select-yunbo-on-train | when: condition b is true | provides: Yunbo Hotel]
[reuse skill: HT-ht01-h03 | when: condition a is true | provides: Qinglan Hotel]
[reuse skill: HT-ht01-h16 | when: condition c is true | provides: Yunbo Hotel]
[reuse skill: HT-ht01-h04 | when: all conditions are false | provides: Qinglan Hotel]

## Verification
Confirm that the correct hotel is selected based on the first true condition (a, b, c) or the default (d) when all are false.

## Constraints / Guardrails
- Only applies when condition b is true for the shared skill.
- Overrides other conditions (a, c, d, e, f) if they are false.
- Assumes no conflicting rules from other conditions.

## Output
Yunbo Hotel (if condition b is true) or Qinglan Hotel (if no conditions are met).
