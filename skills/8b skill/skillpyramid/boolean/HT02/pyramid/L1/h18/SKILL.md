---
name: hotel-selection-with-condition-priority
description: |
  Selects hotel based on condition evaluation priority using shared logic
---

# Hotel Selection with Condition Priority

## Purpose
Determines the correct hotel by evaluating trip conditions in sequence using shared priority logic.

## When to Use
- When selecting hotels based on trip conditions
- When conditions a (early meeting), b (train arrival), c (three nights), or default apply

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on check-in day
- Condition b: Train intercity leg (true for train, false for flight/coach)
- Condition c: Three consecutive nights
- Default: All conditions false
- Hotel options: Qinglan, Hechuan, Yunbo, Songting

## Workflow
1. [reuse skill: condition-evaluation-priority | when: conditions a/b/c/default | provides: priority order]
2. Use the first true condition's mapped hotel
3. If all conditions false, apply default selection

## Verification
- Confirm conditions are evaluated in a → b → c → default order
- Validate hotel matches the first true condition's mapping

## Constraints / Guardrails
- Strict condition evaluation order required
- Hotel mappings are task-specific and not defined here
- Only use this skill when conditions are explicitly checked

## Output
Selected hotel based on priority condition evaluation
