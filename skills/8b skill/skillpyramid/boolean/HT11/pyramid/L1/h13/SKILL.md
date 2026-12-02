---
name: hotel-selection-for-condition-a
description: |
  Selects the correct hotel when condition `a` is true by delegating to a shared condition evaluation framework.
---

# Hotel Selection for Condition `a`

## Purpose
Selects the correct hotel when condition `a` (meeting before 09:00 on check-in day) is true by reusing the standardized condition evaluation framework.

## When to Use
- When a meeting starts strictly before 09:00 on the day after check-in
- When condition `a` is the first true condition in the evaluation sequence

## Inputs / Expected Context
- Observation that condition `a` is true (e.g., meeting at 08:59)
- Task-specific hotel options (Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel)
- Context from the condition-evaluation-logic skill

## Workflow
1. [reuse skill: condition-evaluation-logic | when: `a` is true | provides: hotel selection]
2. Validate hotel selection matches the mapped option for condition `a`

## Verification
- Confirm the first true condition is `a` (meeting before 09:00)
- Validate hotel selection matches the mapped option for condition `a`

## Constraints / Guardrails
- Only applicable when condition `a` is true and evaluates before other conditions
- Relies on condition-evaluation-logic for full condition checking and hotel mapping

## Output
Hotel name corresponding to the first true condition in the evaluation sequence (e.g., Songting Hotel)
