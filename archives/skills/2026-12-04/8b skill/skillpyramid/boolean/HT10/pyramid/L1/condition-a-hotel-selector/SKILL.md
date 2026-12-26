---
name: condition-a-hotel-selector
description: |
  Selects a hotel based on condition `a` (meeting before 09:00) with priority rules for conflicting mappings
---

# Condition A Hotel Selector

## Purpose
Selects a hotel when condition `a` (meeting starts strictly before 09:00 on the day after check-in) is true, using priority rules to resolve conflicting mappings.

## When to Use
When evaluating hotel selection for a trip where condition `a` is true (meeting at 08:59 or earlier on check-in day).

## Inputs / Expected Context
- Trip itinerary with check-in date and meeting schedule
- Lead guest's intercity travel details (train/flight/bus)
- Hotel options: Songting, Yunbo, Hechuan, Qinglan

## Workflow
1. Check if condition `a` is true (meeting at 08:59 or earlier on check-in day)
2. [reuse skill: condition-a-priority-rules | when: a is true | provides: priority rules with Hechuan exclusion]
3. If condition `a` is false, evaluate other conditions in order (b, c, d, e, f)
4. If all conditions fail, use default hotel selection

## Verification
- Confirm meeting time is strictly before 09:00 on check-in day
- Validate hotel selection matches priority rules (Yunbo > Qinglan > Songting)
- Ensure Hechuan Hotel is excluded when `a` is true
- Confirm other conditions are not overriding condition `a`

## Constraints / Guardrails
- Only applies when condition `a` is true
- Priority rules must be explicitly defined in company policy
- Cannot resolve conflicts between conditions `d` and `a`
- Delegates priority logic to condition-a-priority-rules for consistency

## Output
Selected hotel from: Yunbo (highest priority), Qinglan, Songting (Hechuan is excluded)
