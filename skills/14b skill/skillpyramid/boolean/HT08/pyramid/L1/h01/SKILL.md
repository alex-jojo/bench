---
name: HT-ht08-h01
description: |
  Select **Yunbo Hotel** when the lead guest arrives by train **and** arrives at or after 22:00 on the check-in date.
---

# Select Yunbo Hotel for Train + Late Arrival
## Purpose
Select **Yunbo Hotel** when the lead guest arrives by train (condition b) **and** arrives at or after 22:00 on the check-in date (condition d).

## When to Use
When evaluating the first condition in the hotel selection process (b AND d).

## Inputs / Expected Context
- Lead guest's final intercity travel mode
- Hotel arrival date and time
- Scheduled check-in date

## Workflow
1. [reuse skill: atomic-condition-check | when: evaluate condition b | provides: condition b check]
   - Input: travel mode (train)
2. [reuse skill: atomic-condition-check | when: evaluate condition d | provides: condition d check]
   - Input: arrival date/time and check-in date
3. If both **b = true** and **d = true**, select **Yunbo Hotel**.
4. If either condition is false, proceed to evaluate other conditions.

## Verification
- Confirm condition b via [atomic-condition-check] with travel mode input.
- Confirm condition d via [atomic-condition-check] with arrival date/time and check-in date inputs.
- Ensure both conditions are true for **Yunbo Hotel** selection.

## Constraints / Guardrails
- Only applies when both **b** and **d** are true.
- Does not evaluate other conditions (a, c, e, f) in this rule.
- Excludes local transfers after arrival.

## Output
**Yunbo Hotel** if conditions b and d are both true.
