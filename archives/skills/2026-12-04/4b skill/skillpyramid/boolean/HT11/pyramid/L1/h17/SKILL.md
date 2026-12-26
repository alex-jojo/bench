---
name: HT-ht11-h17
description: |
  Determines the contract hotel based on the first true condition (a, b, or d), with a reuse reference to the hotel-selection-based-on-condition-priority skill for priority evaluation.
---

# HT-ht11-h17: Hotel Selection with Priority Conditions

## Purpose
Select the contract hotel based on the first true condition (a, b, or d), with a fallback to the hotel-selection-based-on-condition-priority skill for priority evaluation.

## When to Use
- Condition a (meeting before 09:00 on the day after check-in) is true
- Conditions b (train arrival) and d (arrival after 22:00) are true
- Other conditions (c, e, f) are also true but not the first true condition

## Inputs / Expected Context
- Condition a: Meeting at 08:30 on the day after check-in
- Condition b: Lead guest arrives by train
- Condition d: Arrival time is at or after 22:00 on the check-in date
- Conditions c, e, f: At least three nights, first-time visit, two travelers

## Workflow
1. Check if condition a is true. If true, use the hotel determined by condition a.
2. If condition a is false, [reuse skill: hotel-selection-based-on-condition-priority | when: a is false | provides: priority evaluation and hotel selection]
3. If neither condition a nor the priority evaluation is true, apply other conditions (c, e, f) as per standard rules.

## Verification
- Confirm the first true condition is applied correctly.
- Ensure the hotel-selection-based-on-condition-priority skill is used for priority evaluation when conditions b and d are true.
- Validate that the selected hotel aligns with the first true condition's criteria.

## Constraints / Guardrails
- Only applies when condition a is true, or the priority evaluation is triggered when conditions b and d are true and condition a is false.
- Overrides other conditions (c, e, f) if they are false but not the first true condition.
- Ensures the hotel-selection-based-on-condition-priority skill is only used when conditions b and d are true.

## Output
Hotel selected based on the first true condition or default logic. Specialized rules override when applicable.
