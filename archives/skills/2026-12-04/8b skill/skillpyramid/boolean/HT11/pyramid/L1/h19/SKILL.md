---
name: ht-ht11-h19
description: |
  Hotel selection for instance H19 using shared condition evaluation logic
---

# Hotel Selection for Instance H19

## Purpose
Selects the appropriate hotel based on trip conditions using shared evaluation logic.

## When to Use
- When applying condition evaluation logic to hotel selection for instance H19
- When conditions a-f are part of the decision-making framework

## Inputs / Expected Context
- Observations about meeting times (a), intercity transport (b), stay duration (c), arrival times (d), first visit status (e), and group size (f)
- Task-specific hotel options (Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel)

## Workflow
[reuse skill: condition-evaluation-logic | when: conditions a-f are evaluated | provides: hotel selection based on first true condition]
Validate hotel selection against instance-specific constraints and verify alignment with observed conditions.

## Verification
- Confirm hotel selection matches the first true condition's mapped option
- Validate against instance-specific requirements and constraints

## Constraints / Guardrails
- Relies on shared condition evaluation logic for priority order (a > b > c > d > e > f)
- Must ensure hotel mappings align with instance-specific requirements
- Condition evaluation order cannot be modified

## Output
Hotel name determined by the shared condition evaluation logic
