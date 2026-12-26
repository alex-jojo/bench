---
name: condition-evaluation-priority
description: |
  Reusable condition evaluation framework prioritizing a > b > c > d for hotel selection
---

# Condition Evaluation Priority

## Purpose
Determines hotel selection by evaluating conditions a, b, c, d in priority order (a > b > c > d). Returns the first true condition's mapped hotel or default.

## When to Use
- When selecting hotels based on trip conditions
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
1. Evaluate condition a (meeting before 09:00 next day)
2. If a is true, use its mapped hotel
3. Else evaluate condition b (train arrival)
4. If b is true, use its mapped hotel
5. Else evaluate condition c (3+ consecutive nights)
6. If c is true, use its mapped hotel
7. Else evaluate condition d (arrival ≥22:00 check-in date)
8. If d is true, use its mapped hotel
9. If all false, use default hotel

## Verification
- Confirm first true condition's mapped hotel
- Validate default selection when all conditions false
- Ensure priority order (a > b > c > d) is maintained

## Constraints / Guardrails
- Must follow strict priority order (a > b > c > d)
- Cannot override condition mappings in dependent skills
- Requires complete condition evaluation before default
- Preserves condition-specific hotel mappings in child skills

## Output
- Hotel name based on first true condition or default
