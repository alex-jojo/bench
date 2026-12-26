---
name: HT-ht03-h16
description: |
  Maps condition **a** (early meeting) to Hechuan Hotel via shared evaluation logic.
---

# Hotel Selection for Early Meeting Condition

## Purpose
Select Hechuan Hotel when condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is true, using shared condition evaluation logic.

## When to Use
When condition **a** is explicitly true and the task requires hotel selection based on the public evaluation framework.

## Inputs / Expected Context
- A business trip itinerary with condition **a** evaluated as true.
- Access to the shared `condition-evaluation-for-hotel-selection` skill.

## Workflow
1. [reuse skill: condition-evaluation-for-hotel-selection | when: condition a is true | provides: hotel selection based on ordered condition evaluation]
2. The shared evaluation logic will map condition **a** to Hechuan Hotel as the first applicable rule.

## Verification
- Confirm the shared evaluation logic correctly selected Hechuan Hotel based on condition **a** being true.
- Ensure no higher-priority condition (b, c, d, e, f) was true and overrode this mapping.

## Constraints / Guardrails
- Only applies when condition **a** is explicitly true.
- Relies entirely on the shared evaluation logic's mapping of condition **a** to Hechuan Hotel.

## Output
Hechuan Hotel selected via shared condition evaluation when condition **a** is true.
