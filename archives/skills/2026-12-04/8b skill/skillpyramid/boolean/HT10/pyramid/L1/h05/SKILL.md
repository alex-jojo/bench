---
name: HT-ht10-h05
description: |
  Excludes Hechuan Hotel when condition `a` is true by delegating to priority rules
---

# HT-ht10-h05: Condition A Hotel Exclusion

## Purpose
Excludes Hechuan Hotel as a valid option when condition `a` (meeting before 09:00 on check-in day) is true, delegating priority logic to a shared skill.

## When to Use
When evaluating hotel options for a trip where condition `a` is true (meeting at 08:59 or earlier on check-in day).

## Inputs / Expected Context
- Trip itinerary with check-in date and meeting schedule
- Lead guest's intercity travel details (train/flight/bus)
- Hotel options: Songting, Yunbo, Hechuan, Qinglan

## Workflow
1. Check if condition `a` is true (meeting strictly before 09:00 on check-in day)
2. [reuse skill: condition-a-priority-rules | when: a is true | provides: priority hotel selection]
3. Confirm selected hotel is not Hechuan Hotel (handled by shared skill logic)

## Verification
- Confirm meeting time is strictly before 09:00 on check-in day
- Ensure hotel selection follows priority order (Yunbo > Qinglan > Songting)
- Validate Hechuan Hotel exclusion via shared skill enforcement

## Constraints / Guardrails
- Only applies when condition `a` is true
- Relies on shared priority rules for hotel selection
- Cannot resolve conflicts between conditions `d` and `a`

## Output
Hotel selection excluding Hechuan Hotel, following priority rules: Yunbo (highest priority), Qinglan, Songting
