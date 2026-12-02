---
name: ht-ht09-h05
description: |
  Selects Songting Hotel when hotel arrival time meets condition d (22:00+ on check-in date), using standardized condition evaluation order
---

# Hotel Selection for Condition d

## Purpose
Selects Songting Hotel when hotel arrival time meets condition d (22:00+ on check-in date), using standardized condition evaluation order.

## When to Use
- Hotel arrival time is at or after 22:00 on scheduled check-in date
- Condition evaluation order (a → b → c) must be applied before final selection

## Inputs / Expected Context
- Condition a status (meeting before 09:00 post-check-in)
- Condition b status (train intercity leg)
- Condition c status (three consecutive nights)
- Default hotel option (Songting Hotel)
- Arrival time relative to 22:00 cutoff

## Workflow
1. [reuse skill: condition-evaluation-order | when: condition check | provides: ordered evaluation]
2. If condition d is true, select Songting Hotel
3. If all conditions (a, b, c) are false, apply default logic (Songting Hotel)

## Verification
- Confirm condition d triggers Songting Hotel selection
- Validate that condition-evaluation-order is used for initial checks
- Ensure default logic applies when all conditions fail

## Constraints / Guardrails
- Must be used with proper condition status inputs
- Evaluation order cannot be modified without revalidation
- Default logic must be explicitly defined for each use case

## Output
- Songting Hotel selection when condition d is true
