---
name: HT-ht02-h12
description: |
  Determines hotel selection when condition a is true and the submitted label "Songting Hotel" is incorrect, using the shared condition evaluation priority
---

# Hotel Selection with Condition a Feedback

## Purpose
Identifies the correct hotel when condition a is true and the submitted label "Songting Hotel" is ruled out, using the shared condition evaluation priority.

## When to Use
- When condition a is true (meeting before 09:00 on check-in day)
- When "Songting Hotel" is submitted but incorrect
- When condition evaluation priority is delegated to a shared skill

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on check-in day
- Condition d: Arrival time ≥ 22:00 on check-in date
- Condition e: First visit to destination
- Submitted label: "Songting Hotel" (incorrect)

## Workflow
1. [reuse skill: condition-evaluation-priority | when: conditions a, b, c, or default are to be evaluated | provides: first true condition]
2. Confirm condition a is the first true condition in the ordered list
3. Since "Songting Hotel" is incorrect for condition a, select the hotel mapped to condition a (likely "Qinglan Hotel")
4. Ignore condition d and e as they are not evaluated in this priority sequence

## Verification
- Confirm condition a is prioritized over other conditions
- Validate hotel selection is not "Songting Hotel"
- Ensure condition evaluation follows the shared priority order

## Constraints / Guardrails
- Cannot override the fixed condition evaluation order
- Only applicable when condition a is true and "Songting Hotel" is submitted
- Hotel mappings are task-specific and not defined in this skill

## Output
Hotel selection based on condition a, excluding "Songting Hotel"
