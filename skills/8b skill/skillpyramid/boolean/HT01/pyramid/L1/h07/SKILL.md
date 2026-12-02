---
name: HT-ht01-h07
description: |
  Hotel selection for trip with meeting before 09:00 next day
---

# Hotel Selection for Meeting Before 09:00

## Purpose
Selects hotel based on trip conditions using prioritized condition evaluation.

## When to Use
- When a meeting starts strictly before 09:00 on the day after check-in
- When conditions a-f need prioritized evaluation
- When multiple conditions may apply to a trip

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (a)
- Intercity transportation type (b)
- Stay duration (c)
- Arrival time (d)
- Lead guest's visit status (e)
- Group size (f)

## Workflow
[reuse skill: condition-evaluation-priority | when: conditions a-f are present | provides: prioritized condition evaluation]
1. Trigger condition-evaluation-priority with all trip conditions
2. Return selected hotel from framework output

## Verification
- Confirm condition evaluation follows a > b > c > d priority
- Validate hotel selection matches condition mappings
- Ensure default is used when all conditions are false

## Constraints / Guardrails
- Must follow strict priority order (a > b > c > d)
- Cannot override condition mappings in dependent skills
- Requires complete condition evaluation before default
- Preserves condition-specific hotel mappings in child skills

## Output
- Hotel name based on first true condition or default
