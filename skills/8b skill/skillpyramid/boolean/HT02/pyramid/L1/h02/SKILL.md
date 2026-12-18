---
name: ht-ht02-h02
description: |
  Determines hotel selection by reusing condition evaluation priority logic
---

# Hotel Selection with Condition Priority

## Purpose
Selects the appropriate hotel using a shared condition evaluation priority system.

## When to Use
- When hotel selection depends on trip conditions
- When conditions a, b, c, and default must be evaluated in sequence

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on check-in day
- Condition b: Train intercity leg (true for train, false for flight/coach)
- Condition c: Three consecutive nights
- Default: All conditions false

## Workflow
1. [reuse skill: condition-evaluation-priority | when: conditions a→b→c→default | provides: ordered condition check]
2. Use the first true condition's mapped hotel option
3. If all conditions false, apply default selection

## Verification
- Confirm condition evaluation follows a→b→c→default order
- Validate hotel selection matches the first true condition's mapped option

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c → default)
- No condition overrides the priority order
- Hotel mappings are task-specific and not defined in this skill

## Output
Hotel selection based on the first true condition in the ordered evaluation
