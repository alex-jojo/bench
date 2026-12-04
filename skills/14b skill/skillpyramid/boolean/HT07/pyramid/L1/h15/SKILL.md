---
name: ht-ht07-h15
description: |
  Select Yunbo Hotel when condition c is true, otherwise fall back to default Qinglan Hotel selection via shared logic.
---

# Hotel Selection for Three-Night Stays

## Purpose
Select Yunbo Hotel for bookings with at least three consecutive nights (condition c), and use the default Qinglan Hotel selection via a shared fallback mechanism when condition c is false and all primary conditions (a, b, c) are false.

## When to Use
Triggered when evaluating hotel selection for a trip with a 3-night stay (condition c) or when all primary conditions (a, b, c) are false.

## Inputs / Expected Context
- Evaluation status of conditions a (early meeting), b (train arrival), and c (three-night stay)
- Trip duration data to verify condition c
- No higher-priority conditions (d, e, f) have been evaluated as true

## Workflow
1. Confirm condition c (3+ consecutive nights) is true
2. If true, select Yunbo Hotel
3. If false, check if all three primary conditions (a, b, c) are explicitly false
4. If all three are false, [reuse skill: default-hotel-selection | when: all a, b, c false | provides: Qinglan Hotel selection]
5. Otherwise, defer to other conditions (d, e, f) handled by separate rules

## Verification
- Confirm condition c status and hotel selection when true
- Validate that default-hotel-selection is only used when a, b, c are all false

## Constraints / Guardrails
- Only applies to trips with 3+ consecutive nights or when all primary conditions fail
- Does not override condition d (late arrival) or e (first visit) if they are true
- Requires explicit confirmation of condition c status before applying fallback

## Output
Yunbo Hotel selection when condition c is true, or Qinglan Hotel when all primary conditions (a, b, c) are false via shared fallback logic
