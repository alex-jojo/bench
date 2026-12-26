---
name: condition-a-priority-rules
description: |
  Applies priority rules for hotel selection when condition `a` is true, excluding Hechuan Hotel
---

# Condition A Priority Rules

## Purpose
Determines hotel selection when condition `a` (meeting before 09:00) is true by applying priority rules and excluding Hechuan Hotel.

## When to Use
When evaluating hotel options for a trip where condition `a` is true (meeting at 08:59 or earlier on check-in day).

## Inputs / Expected Context
- Trip itinerary with check-in date and meeting schedule
- Lead guest's intercity travel details (train/flight/bus)
- Hotel options: Songting, Yunbo, Hechuan, Qinglan

## Workflow
1. Confirm condition `a` is true (meeting strictly before 09:00 on check-in day)
2. Apply priority rules in order:
   - First priority: Yunbo Hotel (H09, H18)
   - Second priority: Qinglan Hotel (H04, H08)
   - Third priority: Songting Hotel (H02)
   - Fourth priority: Hechuan Hotel (H01) is explicitly excluded
3. Return selected hotel from the prioritized list

## Verification
- Confirm meeting time is strictly before 09:00 on check-in day
- Validate hotel selection follows priority order (Yunbo > Qinglan > Songting)
- Ensure Hechuan Hotel is excluded when `a` is true

## Constraints / Guardrails
- Only applies when condition `a` is true
- Priority rules must be explicitly defined in company policy
- Cannot resolve conflicts between conditions `d` and `a`

## Output
Selected hotel from: Yunbo (highest priority), Qinglan, Songting (Hechuan is excluded)
