---
name: OD-od02-h18
description: |
  Determines promotion for an order meeting conditions d (subtotal ≥200), e (store-brand item), and a (first order) using shared condition evaluation logic.
---

# Promotion Decision for Order with Subtotal and Store-Brand Items

## Purpose
Applies promotion logic to an order that meets specific conditions using shared evaluation rules.

## When to Use
When an order has a subtotal ≥200 (d), includes a store-brand item (e), and is a first order (a), requiring promotion selection based on condition priority.

## Inputs / Expected Context
- Order facts: a (first order), d (subtotal ≥200), e (store-brand item)
- Promotion options: "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. [reuse skill: Condition-Evaluation-Logic | when: conditions d and e are true | provides: promotion selection]
2. If the first true condition among d, e, and a is met, apply the corresponding promotion.
3. If no conditions apply, default to "No promotion".
4. Validate promotion against feedback to exclude invalid options like "Free shipping".

## Verification
Confirm promotion selection by checking condition evaluation order and feedback validation. Ensure "Free shipping" is excluded as per incorrect submission.

## Constraints / Guardrails
- Relies on shared condition evaluation order from Condition-Evaluation-Logic.
- Cannot override condition priority rules defined in the shared skill.
- Assumes feedback correctly rules out invalid promotions like "Free shipping".

## Output
Promotion label: "CNY 20 off" (preferred), "Free shipping" (ruled out), or "No promotion" based on condition evaluation.
