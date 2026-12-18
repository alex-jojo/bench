---
name: HT-ht02-h08
description: |
  Selects hotel based on condition evaluation priority for instance H08
---

# Hotel Selection for Instance H08

## Purpose
Determines the appropriate hotel by evaluating conditions in priority order and applying the first true condition's mapping.

## When to Use
- For trip itineraries requiring condition-based hotel selection
- When evaluating conditions a (early meeting), b (train arrival), c (three nights), or default

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on check-in day
- Condition b: Train intercity leg (true for train, false for flight/coach)
- Condition c: Three consecutive nights
- Default: All conditions false

## Workflow
1. [reuse skill: condition-evaluation-priority | when: conditions a→b→c→default | provides: condition priority result]
2. Use the condition priority result to select the corresponding hotel mapping:
   - If condition a is true → Songting Hotel
   - If condition b is true → Yunbo Hotel
   - If condition c is true → Hechuan Hotel
   - If default is triggered → Qinglan Hotel

## Verification
- Confirm condition evaluation order matches a→b→c→default
- Validate hotel selection aligns with the first true condition's mapping

## Constraints / Guardrails
- Conditions must be evaluated in strict priority order
- Hotel mappings are task-specific and not defined in this skill
- Default selection applies only when all conditions are false

## Output
Hotel selection based on the first true condition in the ordered evaluation
