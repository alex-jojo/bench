---
name: HT-ht01-h15
description: |
  Hotel selection based on conditions a, b, c, d, e, f with reuse of train arrival logic.
---

# Hotel Selection Based on Conditions

## Purpose
Select the appropriate hotel based on the first true condition among a, b, c, d, e, f, with a reuse of train arrival logic.

## When to Use
When evaluating hotel selection based on the first true condition among a, b, c, d, e, f.

## Inputs / Expected Context
- Conditions a, b, c, d, e, f (boolean values)
- Lead guest's itinerary details

## Workflow
Check conditions in order: a, b, c, d, e, f. Use the first true condition. If condition b is true:
[reuse skill: select-yunbo-on-train | when: condition b is true | provides: Yunbo Hotel]
Else, proceed to evaluate subsequent conditions.

## Verification
Confirm that the first true condition is applied and the corresponding hotel is selected.

## Constraints / Guardrails
- Only applies when the first true condition is met.
- Overrides other conditions (a, c, d, e, f) if they are false.
- Assumes no conflicting rules from other conditions.

## Output
Selected hotel based on the first true condition or default.
