---
name: HT-ht10-h06
description: |
  Excludes Yunbo Hotel when condition `a` is true by reusing standardized priority rules
---

# HT-ht10-h06: Condition A Hotel Exclusion Rule

## Purpose
Excludes Yunbo Hotel from consideration when condition `a` (meeting before 09:00 on check-in day) is true by reusing standardized priority rules.

## When to Use
When evaluating hotel options for a trip where condition `a` is true (meeting at 08:59 or earlier on check-in day).

## Inputs / Expected Context
- Trip itinerary with check-in date and meeting schedule
- Lead guest's intercity travel details (train/flight/bus)
- Hotel options: Songting, Yunbo, Hechuan, Qinglan

## Workflow
1. Confirm condition `a` is true (meeting strictly before 09:00 on check-in day)
2. [reuse skill: condition-a-priority-rules | when: a is true | provides: priority-filtered hotel options]
3. Return hotel selection from the prioritized list (Yunbo > Qinglan > Songting), excluding Hechuan

## Verification
- Confirm meeting time is strictly before 09:00 on check-in day
- Validate hotel selection follows priority order (Yunbo > Qinglan > Songting)
- Ensure Hechuan Hotel is excluded when `a` is true

## Constraints / Guardrails
- Only applies when condition `a` is true
- Relies on condition-a-priority-rules for priority logic
- Cannot resolve conflicts between conditions `d` and `a`

## Output
Selected hotel from: Qinglan (highest priority), Songting (Yunbo and Hechuan excluded)
