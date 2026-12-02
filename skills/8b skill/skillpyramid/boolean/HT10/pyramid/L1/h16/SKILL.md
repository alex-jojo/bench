---
name: HT-ht10-h16
description: |
  Selects hotel based on condition-a priority rules with delegated condition-a logic
---

# HT-ht10-h16 Hotel Selector

## Purpose
Determines hotel selection for trips where condition `a` (early meeting) is true, delegating priority logic to a shared skill.

## When to Use
When evaluating hotel options for a trip where condition `a` is true (meeting strictly before 09:00 on check-in day) and conditions `b` (train arrival) or `e` (first visit) are also true.

## Inputs / Expected Context
- Trip itinerary with check-in date and meeting schedule
- Lead guest's intercity travel details (train/flight/bus)
- Hotel options: Songting, Yunbo, Hechuan, Qinglan
- Condition evaluations: a=true, b=true, e=true, f=true

## Workflow
1. Confirm condition `a` is true (meeting strictly before 09:00 on check-in day)
2. [reuse skill: condition-a-priority-rules | when: a is true | provides: priority-based hotel selection]
3. Confirm train-compatible hotel features for condition `b`
4. Ensure first visit (condition `e`) and multi-traveler (condition `f`) requirements are met

## Verification
- Confirm meeting time is strictly before 09:00 on check-in day
- Validate hotel selection follows priority order (Yunbo > Qinglan > Songting)
- Verify train-compatible hotel features for condition `b`

## Constraints / Guardrails
- Only applies when condition `a` is true
- Relies on condition-a-priority-rules for core selection logic
- Cannot resolve conflicts between conditions `d` and `a`

## Output
Selected hotel from: Yunbo (highest priority), Qinglan, Songting (Hechuan is excluded)
