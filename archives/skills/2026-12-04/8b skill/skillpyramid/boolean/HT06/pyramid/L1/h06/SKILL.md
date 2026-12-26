---
name: hotel-selection-with-condition-evaluation
description: |
  Selects the appropriate hotel using the shared condition evaluation logic
---

# Hotel Selection with Condition Evaluation

## Purpose
Determines the required hotel by evaluating trip conditions through a shared condition-evaluation skill.

## When to Use
When resolving hotel selection for a business trip with specific condition-based rules.

## Inputs / Expected Context
- Condition facts (a, b, c, d, e, f) from the trip itinerary
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. [reuse skill: condition-evaluation | when: conditions are evaluated | provides: first true condition's hotel]
2. Use the output from the condition-evaluation skill to select the final hotel.

## Verification
Confirm the selected hotel matches the first true condition's mapping via the condition-evaluation skill's logic.

## Constraints / Guardrails
- Relies on the condition-evaluation skill's strict order and override rules
- Assumes all conditions and hotel mappings are properly defined in the task context

## Output
The hotel selected based on the first true condition from the shared evaluation sequence
