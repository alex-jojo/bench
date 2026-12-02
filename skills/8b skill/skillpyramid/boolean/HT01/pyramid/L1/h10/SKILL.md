---
name: ht-ht01-h10
description: |
  Hotel selection when condition a (meeting before 09:00 next day) is true
---

# Hotel Selection for Condition a

## Purpose
Selects Songting Hotel when condition a (meeting before 09:00 next day) is true, using the shared condition evaluation framework.

## When to Use
- When condition a is true
- When the first true condition determines hotel selection
- When Yunbo Hotel is ruled out for condition a

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (a)
- Intercity transportation type (b)
- Stay duration (c)
- Arrival time (d)
- Lead guest's visit status (e)
- Group size (f)

## Workflow
1. [reuse skill: condition-evaluation-priority | when: condition a is true | provides: priority-based hotel selection]
2. If condition a is true, select Songting Hotel (as confirmed by feedback ruling out Yunbo Hotel)
3. If condition a is false, the shared framework's priority order (a > b > c > d) is applied

## Verification
- Confirm Songting Hotel is selected when condition a is true
- Validate that Yunbo Hotel is excluded for condition a
- Ensure the shared framework's priority order is maintained

## Constraints / Guardrails
- Must use the shared condition evaluation framework
- Cannot override the confirmed mapping of condition a to Songting Hotel
- Requires complete condition evaluation before default
- Preserves condition-specific hotel mappings in child skills

## Output
- Songting Hotel when condition a is true
- Default hotel when all conditions are false
