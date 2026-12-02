---
name: HT-ht01-h19
description: |
  Selects Qinglan Hotel when condition a (meeting before 09:00 next day) is true, leveraging prioritized condition evaluation framework
---

# Hotel Selection for Condition a

## Purpose
Selects Qinglan Hotel when condition a is met, leveraging prioritized condition evaluation framework

## When to Use
- When condition a (meeting before 09:00 next day) is true
- When evaluating hotel selection with condition priority rules

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (a)
- Intercity transportation type (b)
- Stay duration (c)
- Arrival time (d)
- Lead guest's visit status (e)
- Group size (f)

## Workflow
1. [reuse skill: condition-evaluation-priority | when: conditions a-d | provides: prioritized hotel selection]
2. If condition a is true, return Qinglan Hotel
3. If condition a is false, follow framework's default selection

## Verification
- Confirm condition a is evaluated first
- Validate Qinglan Hotel selection when condition a is true
- Ensure framework handles other conditions when a is false

## Constraints / Guardrails
- Must follow a > b > c > d priority order
- Cannot override framework's condition mappings
- Requires complete condition evaluation before default
- Preserves condition-specific hotel mappings in child skills

## Output
- Qinglan Hotel when condition a is true
- Default hotel selection when condition a is false
