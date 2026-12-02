---
name: HT-ht12-h19
description: |
  Select Songting Hotel when three consecutive nights (condition c) is the first true condition in the a → b → c priority sequence
---

# Hotel Selection for Three-Night Stays

## Purpose
Assign Songting Hotel when a trip meets the three-consecutive-nights condition (c) and no higher-priority conditions (a or b) are true, using enforced condition priority

## When to Use
When evaluating hotel options for itineraries with three or more consecutive nights, after verifying condition evaluation order

## Inputs / Expected Context
- Condition a (meeting before 09:00 on check-in day after)
- Condition b (train intercity leg)
- Condition c (three consecutive nights)
- Condition evaluation priority (a > b > c)

## Workflow
1. [reuse skill: condition-priority-enforcement | when: "condition check" | provides: "priority sequence result"]
2. If condition c is the first true condition in the a → b → c sequence:
   - Assign **Songting Hotel**
3. If any higher-priority condition (a or b) is true first:
   - Follow the hotel assignment from the condition-priority-enforcement skill
4. If all conditions are false:
   - Use the default hotel selection from the condition-priority-enforcement skill

## Verification
Confirm Songting Hotel is selected only when condition c is the first true condition in the priority sequence

## Constraints / Guardrails
- Strict adherence to a > b > c priority order enforced by condition-priority-enforcement
- Cannot override condition evaluation sequence
- Requires complete condition evaluation before hotel assignment

## Output
Hotel selection result based on condition evaluation priority
