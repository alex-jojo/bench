---
name: HT-ht01-h19
description: |
  Select Qinglan Hotel when condition a is true, or reuse select-yunbo-on-train for train arrivals (condition b) when a is false.
---

# Hotel Selection with Train Arrival Override

## Purpose
Select Qinglan Hotel when condition a is true, or reuse select-yunbo-on-train for train arrivals (condition b) when a is false.

## When to Use
When condition a (meeting before 09:00 on day after check-in) is true, or when condition b (train arrival) is true and a is false.

## Inputs / Expected Context
- Condition a: true (meeting before 09:00 on day after check-in)
- Condition b: true (train arrival) when a is false
- Other conditions (c, d, e, f) are evaluated only if a and b are false.

## Workflow
[reuse skill: HT-ht01-h19 | when: condition a is true | provides: Qinglan Hotel]  
[reuse skill: select-yunbo-on-train | when: condition b is true and a is false | provides: Yunbo Hotel]

## Verification
Confirm that condition a is true (Qinglan Hotel) or condition b is true with a false (Yunbo Hotel). Check that other conditions are not conflicting.

## Constraints / Guardrails
- Prioritizes condition a first. If a is true, overrides all other conditions.
- Only applies select-yunbo-on-train when condition b is true and a is false.
- Assumes no conflicting rules from other conditions (c, d, e, f) when a and b are false.

## Output
Qinglan Hotel (when a is true) or Yunbo Hotel (when b is true and a is false)
