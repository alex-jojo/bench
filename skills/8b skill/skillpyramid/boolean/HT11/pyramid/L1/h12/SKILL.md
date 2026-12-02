---
name: ht-ht11-h12
description: |
  Hotel selection for instance H12 using shared condition evaluation logic
---

# Skill Induction for Instance H12

## Purpose
Selects the correct hotel by reusing the shared condition evaluation logic for trip itinerary analysis.

## When to Use
- For hotel selection in trip instances with specific condition evaluations
- When conditions a-f are part of the decision-making framework

## Inputs / Expected Context
- Observations about meeting times (a), intercity transport (b), stay duration (c), arrival times (d), first visit status (e), and group size (f)
- Task-specific hotel options (Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel)

## Workflow
1. [reuse skill: condition-evaluation-logic | when: condition evaluation needed | provides: hotel selection based on first true condition]
2. Use the output hotel name as the final selection

## Verification
- Confirm the first true condition in the evaluation sequence
- Validate hotel selection matches the condition's mapped option

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a > b > c > d > e > f)
- Only the first true condition determines the selection
- Hotel mappings are task-specific and vary across implementations

## Output
Hotel name corresponding to the first true condition in the evaluation sequence
