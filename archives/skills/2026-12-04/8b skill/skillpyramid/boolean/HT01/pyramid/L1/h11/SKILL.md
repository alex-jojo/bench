---
name: HT-ht01-h11
description: |
  Determines hotel selection when train arrival (b) and 3-night stay (c) conditions apply, using shared condition evaluation framework
---

# Hotel Selection for Train Arrival and 3-Night Stay

## Purpose
Selects hotel based on train arrival (b) and 3-night stay (c) conditions using shared condition evaluation priority logic.

## When to Use
- When lead guest arrives by train (b = true)
- When stay includes three consecutive nights (c = true)
- When condition evaluation framework is required

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Intercity transportation type (b)
- Stay duration (c)
- Meeting schedule (a)
- Arrival time (d)
- Lead guest's visit status (e)
- Group size (f)

## Workflow
[reuse skill: condition-evaluation-priority | when: conditions a-f apply | provides: prioritized condition checking]
1. Evaluate conditions using shared priority framework (a > b > c > d)
2. Return hotel selection based on first true condition or default

## Verification
- Confirm condition b or c is met based on trip data
- Validate hotel selection matches mapped condition
- Ensure priority order is maintained through shared framework

## Constraints / Guardrails
- Must use shared condition evaluation framework
- Cannot override condition mappings in shared skill
- Requires complete condition evaluation before default
- Preserves condition-specific hotel mappings in child skills

## Output
- Hotel name based on first true condition or default
