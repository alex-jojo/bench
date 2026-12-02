---
name: HT-ht01-h05
description: |
  Selects Qinglan Hotel when condition `a` (early morning meeting) is true
---

# Hotel Selection for Early Morning Meetings

## Purpose
Selects Qinglan Hotel when a meeting starts strictly before 09:00 on the day after check-in.

## When to Use
- When evaluating hotel options with an early morning meeting
- When condition `a` is true and other conditions are false or irrelevant
- As a specific case within the condition evaluation priority framework

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (a)
- Intercity transportation type (b)
- Stay duration (c)
- Arrival time (d)
- Lead guest's visit status (e)
- Group size (f)

## Workflow
1. [reuse skill: condition-evaluation-priority | when: conditions a-d are evaluated | provides: prioritized hotel selection]
2. If the first true condition is `a` (meeting before 09:00 next day), select **Qinglan Hotel**
3. If no conditions are met, follow the default selection from the shared framework

## Verification
- Confirm Qinglan Hotel is selected when `a` is true
- Validate default behavior when all conditions are false
- Ensure priority order (a > b > c > d) is respected

## Constraints / Guardrails
- Only applies when `a` is the first true condition
- Cannot override condition mappings in the shared framework
- Requires complete condition evaluation before default
- Preserves condition-specific hotel mappings in child skills

## Output
- **Qinglan Hotel** when condition `a` is true
- Default hotel selection when all conditions are false
