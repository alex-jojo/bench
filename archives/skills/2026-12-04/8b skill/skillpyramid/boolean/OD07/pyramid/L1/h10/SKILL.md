---
name: OD-od07-h10
description: |
  Determines promotion for orders meeting first-order, membership, and weekend placement conditions using shared condition evaluation logic.
---

# OD-od07-h10 Promotion Logic

## Purpose
Applies promotion based on first-order (a), membership (b), and weekend placement (f) conditions using shared condition evaluation logic.

## When to Use
When resolving promotions for orders that are first orders (a), belong to members (b), and were placed on weekends (f).

## Inputs / Expected Context
- Condition facts a (first order), b (membership), f (weekend)
- Reuse of shared condition evaluation logic from Condition-Evaluation-Order

## Workflow
1. [reuse skill: Condition-Evaluation-Order | when: a, b, f | provides: first true condition promotion]
2. If the first true condition among a, b, f is met, apply corresponding promotion.
3. If none of a, b, f are true, default to "No promotion".

## Verification
- Confirm promotion is applied based on the first true condition in the evaluation sequence.
- Validate "No promotion" is selected when a, b, f are all false.

## Constraints / Guardrails
- Strictly follows the shared condition evaluation order (a → b → c → d → e → f).
- Cannot modify condition precedence or override shared logic.
- Requires accurate tracking of a, b, f truth values.

## Output
Promotion label determined by the first true condition in the evaluation sequence.
