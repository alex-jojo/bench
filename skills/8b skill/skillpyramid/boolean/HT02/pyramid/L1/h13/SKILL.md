---
name: HT-ht02-h13
description: |
  Selects Songting Hotel when condition `a` is true, using shared condition evaluation logic
---

# Hotel Selection for Condition `a`

## Purpose
Selects Songting Hotel when condition `a` (early meeting) is the first true condition in the evaluation priority.

## When to Use
- When evaluating hotel selection based on trip conditions
- When condition `a` is true and other conditions are false or lower priority

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on check-in day
- Condition b: Train intercity leg (true for train, false for flight/coach)
- Condition c: Three consecutive nights
- Default: All conditions false

## Workflow
1. [reuse skill: condition-evaluation-priority | when: conditions a/b/c are checked | provides: condition priority result]
2. If the first true condition is `a`, select **Songting Hotel**
3. If `a` is false, evaluate other conditions using the shared logic

## Verification
- Confirm condition `a` is the first true condition in the ordered list
- Validate hotel selection matches the condition's mapped option (Songting Hotel)

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c → default)
- No condition overrides the priority order
- Hotel mappings are task-specific and not defined in this skill

## Output
Hotel selection based on condition `a` priority
