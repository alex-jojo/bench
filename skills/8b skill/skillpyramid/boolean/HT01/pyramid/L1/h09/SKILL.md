---
name: ht-ht01-h09
description: |
  Selects Qinglan Hotel when the lead guest's final intercity leg is a train (condition b)
---

# Hotel Selection for Train Arrival

## Purpose
Selects Qinglan Hotel when the lead guest's final intercity leg is a train (condition b).

## When to Use
- When the lead guest arrives via train (b = true)
- When condition b is evaluated using the shared priority framework

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Intercity transportation type (b)
- Meeting schedule (a)
- Stay duration (c)
- Arrival time (d)
- Lead guest's visit status (e)
- Group size (f)

## Workflow
[reuse skill: condition-evaluation-priority | when: condition b is true | provides: Qinglan Hotel]
1. Evaluate conditions a, b, c, d in priority order (a > b > c > d)
2. If condition b (train arrival) is true, return Qinglan Hotel
3. If all conditions false, use default hotel selection

## Verification
- Confirm Qinglan Hotel is selected when b = true
- Validate priority order (a > b > c > d) is maintained
- Ensure default selection when all conditions false

## Constraints / Guardrails
- Must follow strict priority order (a > b > c > d)
- Cannot override condition mappings in shared framework
- Requires complete condition evaluation before default
- Preserves condition-specific hotel mappings in child skills

## Output
- Qinglan Hotel when condition b is true
- Default hotel when all conditions false
