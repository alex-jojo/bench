---
name: ht-ht08-h18
description: |
  Selects hotel based on condition evaluation results with fallback to Yunbo when conditions a, b, and c are false
---

# Hotel Selection Based on Condition Evaluation

## Purpose
Selects the appropriate hotel by leveraging the standardized condition evaluation workflow and applying specific hotel mappings based on the evaluated conditions.

## When to Use
- When conditions a, b, c, or their negations are explicitly met
- When the default fallback is required
- When avoiding Qinglan Hotel in condition-false scenarios

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (condition a)
- Intercity transportation type (condition b)
- Booking duration (condition c)
- Arrival time relative to check-in date (condition d)
- Lead guest's visit history (condition e)
- Group size (condition f)

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: conditions a → b → c are evaluated | provides: first true condition or default]
2. Output the selected hotel from [Songting Hotel, Yunbo Hotel, Hechuan Hotel]

## Verification
- Confirm condition evaluation workflow is invoked
- Validate hotel selection matches condition mappings
- Ensure Qinglan Hotel is excluded when conditions a, b, and c are false

## Constraints / Guardrails
- Strictly follows condition evaluation order (a → b → c)
- Explicitly avoids Qinglan Hotel in condition-false scenarios
- Assumes condition-evaluation-workflow handles all condition logic
- Does not handle hotel-specific mappings directly

## Output
- Selected hotel from [Songting Hotel, Yunbo Hotel, Hechuan Hotel] 
- Never selects Qinglan Hotel when conditions a, b, and c are false
