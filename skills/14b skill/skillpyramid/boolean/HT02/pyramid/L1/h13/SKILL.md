---
name: HT-ht02-h13
description: |
  Maps condition a to Songting Hotel using core evaluation logic
---

# Hotel Selection for Condition a

## Purpose
Delegate condition evaluation to core logic and select Songting Hotel when condition a is true

## When to Use
When evaluating business trip itineraries where condition a (meeting starts before 09:00 the day after check-in) applies

## Inputs / Expected Context
- Boolean status of conditions a-f
- Hotel mapping configuration (managed by higher-level skills)
- [reuse skill: core-condition-evaluation-logic | when: condition evaluation needed | provides: first true condition in a→b→c→d→e→f sequence]

## Workflow
1. Use core condition evaluation logic to determine the first true condition in sequence (a → b → c → d → e → f)
2. If the first true condition is **a**, select Songting Hotel
3. If the first true condition is not **a**, use the hotel associated with the first true condition via core logic

## Verification
Confirm:
- Core evaluation logic was used in strict order
- Songting Hotel was selected when condition a was true
- Correct fallback behavior when condition a was false

## Constraints / Guardrails
- Must rely on core logic for evaluation sequence
- Cannot override condition priority order
- Hotel mappings must be explicitly defined in higher-level skills

## Output
Songting Hotel when condition a is true, or result from core evaluation logic otherwise
