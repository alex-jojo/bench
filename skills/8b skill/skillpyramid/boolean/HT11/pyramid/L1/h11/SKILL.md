---
name: hotel-selection-with-condition-evaluation
description: |
  Selects the appropriate hotel based on trip conditions using a shared evaluation framework with task-specific hotel mappings
---

# Hotel Selection with Condition Evaluation

## Purpose
Selects the appropriate hotel based on trip itinerary details using a shared condition evaluation framework with task-specific hotel mappings.

## When to Use
- When selecting a hotel based on trip itinerary details
- When conditions a-f are part of the decision-making framework

## Inputs / Expected Context
- Observations about meeting times (a), intercity transport (b), stay duration (c), arrival times (d), first visit status (e), and group size (f)
- Task-specific hotel options (Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel)

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f are available | provides: first true condition priority]
2. Use the hotel mapping defined in this skill for the identified condition
3. If no conditions are met, use the default hotel selection

## Verification
- Confirm the first true condition in the evaluation sequence
- Validate hotel selection matches the condition's mapped option

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a > b > c > d > e > f)
- Hotel mappings are task-specific and vary across implementations
- Only the first true condition determines the selection

## Output
Hotel name corresponding to the first true condition in the evaluation sequence
