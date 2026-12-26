---
name: HT-ht01-h17
description: |
  Rules out Songting Hotel for train arrivals (b = true) using condition evaluation framework
---

# Hotel Selection for Train Arrivals

## Purpose
Identifies hotels incompatible with train arrival conditions (b = true) by leveraging shared condition evaluation logic.

## When to Use
- When evaluating hotel options for trips with train arrivals
- When excluding specific hotels based on transportation type
- When condition b (train arrival) is true

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Intercity transportation type (b)
- Lead guest's visit status (e)
- Group size (f)
- Condition evaluation results from shared framework

## Workflow
1. [reuse skill: condition-evaluation-priority | when: b = true | provides: condition priority logic]
2. If condition b is true: 
   - Exclude Songting Hotel from consideration
   - Select from remaining options: Yunbo Hotel, Hechuan Hotel, Qinglan Hotel
   - Follow specific mappings defined in child skills for b = true cases

## Verification
- Confirm Songting Hotel is excluded for train arrivals
- Validate hotel selection from remaining options
- Ensure condition evaluation framework is properly referenced

## Constraints / Guardrails
- Cannot override shared condition evaluation priority
- Must maintain compatibility with all condition mappings
- Requires complete condition evaluation before final selection
- Preserves original exclusion logic for b = true cases

## Output
- Hotel name excluding Songting Hotel for train arrivals
- Condition evaluation results from shared framework
