---
name: hotel-selection-train-arrival
description: |
  Selects the appropriate hotel for trips arriving via train using shared condition evaluation logic with train-specific exclusions
---

# Hotel Selection for Train Arrival

## Purpose
Selects the appropriate hotel for trips arriving via train (b = true) using shared condition evaluation logic with train-specific exclusions.

## When to Use
When evaluating business trips with train arrival (b = true) and specific condition combinations.

## Inputs / Expected Context
- Condition facts (a, b, c, d, e, f) derived from the trip itinerary
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. [reuse skill: condition-evaluation | when: conditions are evaluated | provides: first true condition]
2. If the first true condition is b (train arrival), select a hotel not associated with "Yunbo Hotel"
3. Otherwise, use the result from condition-evaluation

## Verification
Confirm the selected hotel aligns with the first true condition's mapping while excluding "Yunbo Hotel" for train arrivals.

## Constraints / Guardrails
- Must use the shared condition-evaluation logic for consistency
- "Yunbo Hotel" is explicitly excluded for train arrivals (b = true)
- Maintains task-specific logic for final selection

## Output
The hotel selected based on the first true condition from the evaluation sequence, with "Yunbo Hotel" excluded for train arrivals
