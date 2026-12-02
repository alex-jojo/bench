---
name: hotel-selection-train-arrival
description: |
  Selects Qinglan Hotel when lead guest arrives via train (condition `b = true`)
---

# Hotel Selection via Train Arrival

## Purpose
Selects **Qinglan Hotel** when the lead guest arrives via train (condition `b = true`). This rule is triggered by the train arrival condition in the shared condition-evaluation-priority framework.

## When to Use
- When the lead guest's intercity transport is a train (condition `b = true`)
- When no higher-priority conditions (a, c, d) are met
- When the default hotel selection is required

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Intercity transportation type (b)
- Lead guest's visit status (e)
- Group size (f)

## Workflow
[reuse skill: condition-evaluation-priority | when: `b = true` | provides: priority-based hotel selection]
1. Evaluate conditions a, b, c, d in priority order (a > b > c > d)
2. If condition `b = true` (train arrival), select **Qinglan Hotel**
3. If no conditions are met, use default hotel (Qinglan Hotel)

## Verification
- Confirm **Qinglan Hotel** is selected when `b = true` and higher-priority conditions (a, c, d) are false
- Validate default selection when all conditions are false
- Ensure train arrival (`b = true`) overrides lower-priority conditions

## Constraints / Guardrails
- Only applies when `b = true` (train arrival)
- Cannot override higher-priority conditions (a, c, d)
- Preserves default hotel selection when no conditions are met
- Requires complete condition evaluation before default

## Output
- **Qinglan Hotel** when `b = true` and higher-priority conditions are false
- Default hotel (Qinglan Hotel) when all conditions are false
