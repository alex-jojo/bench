---
name: od-od01-h06
description: |
  Applies "No promotion" default when all conditions (a-f) are false by reusing shared condition evaluation logic.
---

# OD-od01-h06 Promotion Decision

## Purpose
Applies the default promotion "No promotion" when all conditions (a-f) are false by reusing shared condition evaluation logic.

## When to Use
When all six facts (a-f) are false, and the default promotion needs to be applied through shared condition evaluation.

## Inputs / Expected Context
- Fact a: First order (always false in this case)
- Fact b: Membership status (not "Member")
- Fact c: Order placed via app (not applicable here)
- Fact d: Subtotal ≥200 (false)
- Fact e: Store-brand item (false)
- Fact f: Weekend placement (false)

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: d, e, f facts are false | provides: condition sequence evaluation]
2. Confirm all three conditions (d, e, f) are false
3. Apply default promotion "No promotion" as per shared logic

## Verification
Confirm the reuse skill returns "No promotion" when all three conditions are false. Validate the default is correctly applied.

## Constraints / Guardrails
- Requires the evaluate-promotion-conditions skill to be available
- Only applicable when all six facts are false
- Maintains the original workflow's default promotion outcome

## Output
The promotion label "No promotion" when all conditions (a-f) are false.
