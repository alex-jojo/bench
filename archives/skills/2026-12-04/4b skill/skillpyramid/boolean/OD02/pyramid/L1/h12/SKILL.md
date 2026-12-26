---
name: OD-od02-h12
description: |
  Applies "Free shipping" promotion when order is placed through the app and includes a store-brand item, delegating to condition-based-promotion-assignment for condition evaluation.
---

# Condition-Based Promotion Assignment for App + Store-Brand Item

## Purpose
Applies "Free shipping" promotion when order is placed through the app and includes a store-brand item, leveraging a shared condition evaluation framework.

## When to Use
When determining promotions for orders placed via the app that include store-brand items.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend)
- Condition-based-promotion-assignment skill for sequential condition evaluation

## Workflow
[reuse skill: condition-based-promotion-assignment | when: c and e are true | provides: first true condition's promotion]
```

```text
name: condition-based-promotion-assignment
description: Evaluates order conditions in sequence to apply the first valid promotion.

# Condition-Based Promotion Assignment

## Purpose
Applies the first true condition's promotion when evaluating order criteria in sequence.

## When to Use
When determining promotions based on order conditions evaluated in a specific order.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend)
- Promotion rules defined by condition priority

## Workflow
1. Evaluate conditions in sequence: a → b → c → d → e → f
2. Apply the promotion associated with the first true condition
3. If no conditions are true, apply "No promotion"

## Verification
- Confirm the order facts match the evaluated conditions
- Validate the promotion aligns with the first true condition's rule
- Ensure condition priority is respected

## Constraints / Guardrails
- Conditions must be evaluated in the specified order
- Promotion rules must be explicitly defined for each condition
- "No promotion" applies only when all conditions are false

## Output
The promotion applied based on the first true condition: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
