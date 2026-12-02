---
name: HT-ht01-h16
description: |
  Maps train arrival (condition b = true) to Yunbo Hotel using priority-based evaluation
---

# Train Arrival Hotel Mapping

## Purpose
Selects Yunbo Hotel when the lead guest's intercity leg is a train (condition b = true), following the condition evaluation priority framework.

## When to Use
- When condition b (train arrival) is true
- As part of priority-based hotel selection workflow

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Intercity transportation type (b)
- Condition evaluation priority framework

## Workflow
1. [reuse skill: condition-evaluation-priority | when: b = true | provides: hotel selection]
2. If condition b is true, return **Yunbo Hotel**
3. If condition b is false, follow the priority framework's default evaluation

## Verification
- Confirm Yunbo Hotel selection when train arrival (b = true)
- Validate framework fallback when b is false

## Constraints / Guardrails
- Only applies when condition b is explicitly true
- Must follow the a > b > c > d priority order
- Cannot override framework's default behavior

## Output
- **Yunbo Hotel** when condition b is true
- Framework-determined hotel when condition b is false
