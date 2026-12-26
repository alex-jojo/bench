---
name: OD-od07-h07
description: |
  Determines promotion application when all conditions are false, delegating condition evaluation to a shared logic skill.
---

# OD-od07-h07 Promotion Resolution

## Purpose
Applies the "No promotion" default when all condition checks fail, using shared condition evaluation logic.

## When to Use
When resolving promotions and all condition facts (a, b, c, d, e, f) are false.

## Inputs / Expected Context
- Condition facts a (first order), b (membership), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Evaluation order of conditions (a → b → c → d → e → f)

## Workflow
1. [reuse skill: Condition-Evaluation-Order | when: conditions need sequential checking | provides: first true condition promotion]
2. If the evaluation result is no promotion, apply default promotion "No promotion".

## Verification
- Confirm "No promotion" is selected when all conditions are false.
- Validate that the shared condition evaluation logic correctly identifies false conditions.

## Constraints / Guardrails
- Relies on accurate condition truth values from input context.
- Cannot override condition precedence defined in the shared skill.

## Output
Promotion label "No promotion" when all conditions are false.
