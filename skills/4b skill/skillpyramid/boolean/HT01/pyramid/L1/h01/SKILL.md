---
name: HT-ht01-h01
description: |
  Determine the correct hotel based on the first true condition (a, d, e) or default, with a reuse reference for train arrivals.
---

# Hotel Selection Logic

## Purpose
Select the correct hotel based on the first true condition (a, d, e) or default, with a specific rule for train arrivals (condition b).

## When to Use
When evaluating hotel selection criteria, prioritize condition b (train arrival) first. If condition b is true, use the dedicated train arrival rule. Otherwise, check conditions a, d, or e in order.

## Inputs / Expected Context
- Condition a: meeting before 09:00
- Condition b: train arrival (true/false)
- Condition c: at least three consecutive nights
- Condition d: arrival at 22:00 or later
- Condition e: first visit to destination
- Condition f: at least two people on trip
- Default: fallback hotel selection

## Workflow
[reuse skill: select-yunbo-on-train | when: condition b is true | provides: Yunbo Hotel]  
If condition b is true, select Yunbo Hotel as per the dedicated train arrival rule.  
If condition b is false, evaluate conditions a, d, or e in order:  
- If condition a is true (meeting before 09:00), select hotel based on this condition.  
- If condition d is true (arrival at 22:00 or later), select hotel based on this condition.  
- If condition e is true (first visit), select hotel based on this condition.  
- If none of the above, use the default hotel selection.

## Verification
Confirm that:  
- Condition b is evaluated first, and the hotel-selection-train-arrival skill is used when applicable.  
- Conditions a, d, e are checked in order if condition b is false.  
- The correct hotel matches the first true condition or default.

## Constraints / Guardrails
- Only applies when condition b is true.  
- Overrides other conditions (a, c, d, e, f) if they are false.  
- Assumes no conflicting rules from other conditions.  
- Maintains original logic for non-train arrival scenarios.

## Output
Yunbo Hotel (when condition b is true) or hotel based on first true condition (a, d, e) or default.
