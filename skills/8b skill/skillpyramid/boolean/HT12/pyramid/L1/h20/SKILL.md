---
name: HT-ht12-h20
description: |
  Select Songting Hotel when condition a (meeting before 09:00 on check-in day after) is true, using shared condition priority enforcement
---

# Hotel Selection Based on Condition a

## Purpose
Select Songting Hotel when a meeting starts strictly before 09:00 on the morning after the scheduled check-in date

## When to Use
When evaluating hotel options with a priority condition about early morning meetings

## Inputs / Expected Context
- Trip itinerary with check-in date and meeting time
- Condition a status (true/false)

## Workflow
1. [reuse skill: condition-priority-enforcement | when: conditions a, b, c | provides: priority order]
2. If condition a is true, select Songting Hotel
3. If a is false, let the shared priority enforcement handle subsequent conditions (b → c)
4. If all conditions are false, use default hotel selection

## Verification
Confirm Songting Hotel is selected when a meeting starts at 08:59 or earlier on the check-in day after

## Constraints / Guardrails
- Only applies when condition a is true
- Relies on shared priority enforcement for full logic
- Does not handle other hotel mappings

## Output
Hotel selection result based on condition a priority
