---
name: HT-ht12-h17
description: |
  Determines hotel selection when condition a is true, excluding Songting Hotel
---

# Hotel Selection for Condition a

## Purpose
Identify the correct hotel when condition a (meeting before 09:00 on check-in day after) is true, excluding Songting Hotel

## When to Use
When evaluating hotel options with condition a met and needing to exclude Songting Hotel

## Inputs / Expected Context
- Condition a (meeting before 09:00 on check-in day after)
- Condition b (train intercity leg)
- Condition c (three consecutive nights)
- Condition d (arrival after 22:00 on check-in date)
- Condition e (first visit)
- Condition f (multiple travelers)

## Workflow
1. [reuse skill: condition-priority-enforcement | when: conditions a→b→c | provides: condition priority]
2. If condition a is true:
   - Exclude "Songting Hotel" as the correct option
   - Evaluate remaining hotels based on conditions d (arrival timing) or b (train intercity leg)
3. If condition a is false, follow the shared condition evaluation order

## Verification
Confirm "Songting Hotel" is excluded when condition a is true, and other hotels are selected based on subsequent conditions

## Constraints / Guardrails
- Only applies when condition a is explicitly true
- Does not override condition evaluation order from shared skill
- Requires additional validation for conditions d and b when a is true

## Output
Hotel selection result excluding "Songting Hotel" when condition a is met
