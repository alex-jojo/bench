---
name: HT-ht01-h13
description: |
  Selects Qinglan Hotel when the lead guest arrives by train (condition b = true) using shared condition evaluation logic
---

# Hotel Selection for Train Arrival

## Purpose
Selects Qinglan Hotel when the lead guest arrives by train (condition b = true), leveraging the shared condition evaluation framework.

## When to Use
- When the lead guest's intercity transport is a train (b = true)
- When condition b is the first true condition in priority order (a > b > c > d)

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Intercity transportation type (b)
- Meeting schedule (a)
- Stay duration (c)
- Arrival time (d)
- Lead guest's visit status (e)
- Group size (f)

## Workflow
1. [reuse skill: condition-evaluation-priority | when: train arrival | provides: priority-based hotel selection]
2. If condition b is true and no higher-priority condition (a) applies:
   - Return **Qinglan Hotel**
3. Else:
   - Follow the shared framework's default selection

## Verification
- Confirm Qinglan Hotel is selected when b = true and no higher-priority condition (a) applies
- Validate fallback to shared framework when multiple conditions are true

## Constraints / Guardrails
- Must respect priority order (a > b > c > d)
- Cannot override shared condition mappings
- Requires complete condition evaluation before default
- Preserves train-arrival-specific hotel mapping

## Output
- **Qinglan Hotel** when condition b is true and no higher-priority condition applies
- Default hotel selection from shared framework otherwise
