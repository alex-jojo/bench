---
name: CNY-20-off-promotion
description: |
  Applies a CNY 20 discount when condition d (subtotal ≥200) is the first true condition in the evaluation sequence, using shared condition evaluation logic.
---

# CNY 20 Off Promotion

## Purpose
Determines when a CNY 20 discount applies based on the merchandise subtotal condition, using shared condition evaluation logic.

## When to Use
When evaluating promotions, check if condition d (subtotal ≥200) is the first true condition in the evaluation sequence.

## Inputs / Expected Context
- Merchandise subtotal (d)
- Evaluation order of conditions (a → b → c → d → e → f)
- Condition facts a (first order), b (membership), c (app), d (subtotal ≥200), e (store-brand), f (weekend)

## Workflow
1. [reuse skill: Condition-Evaluation-Order | when: condition d | provides: promotion selection]
2. If the first true condition is d, apply "CNY 20 off" promotion.
3. If other conditions (e.g., e, f) are also true, prioritize d due to its evaluation order.
4. Confirm no higher-priority promotions (e.g., "Free shipping") override this discount.

## Verification
- Validate that "CNY 20 off" is selected when d is the first true condition.
- Ensure conflicting promotions (e.g., "Free shipping") are not applied if d takes precedence.

## Constraints / Guardrails
- Relies on Condition-Evaluation-Order to determine condition precedence.
- Does not apply if higher-priority promotions (e.g., membership-based) are explicitly active.
- Requires accurate subtotal calculation excluding shipping and discounts.

## Output
Promotion label "CNY 20 off" when condition d is the first true condition in the evaluation sequence.
