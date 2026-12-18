---
name: HT-ht11-h16
description: |
  Determines hotel selection when the lead guest arrives via train (fact b = true)
---

# Hotel Selection for Train Arrivals

## Purpose
Selects Yunbo Hotel when the lead guest's intercity leg is a train (fact b = true), following the strict condition evaluation order.

## When to Use
When the lead guest's intercity leg is a train (fact b = true) and the evaluation order (a → b → c) applies.

## Inputs / Expected Context
- Trip itinerary with conditions a, b, c, d, e, f
- Confirmation that fact b = true (train arrival)

## Workflow
[reuse skill: condition-evaluation-order | when: condition check | provides: ordered decision logic]
1. Evaluate conditions in sequence: a → b → c
2. If condition `b` (train intercity arrival) is true, select **Yunbo Hotel**
3. If `b` is false, proceed to evaluate subsequent conditions

## Verification
Confirm Yunbo Hotel is selected when fact b = true and no higher-priority condition (a) is met.

## Constraints / Guardrails
- Only applies when fact b = true
- Respects the strict evaluation order from condition-evaluation-order
- Does not override lower-priority conditions (a, c)

## Output
Yunbo Hotel selection when fact b = true and no higher-priority condition is met
