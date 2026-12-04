---
name: promotion-evaluation-logic
description: |
  Evaluates promotions by sequentially checking three predefined conditions with all six facts uniquely assigned across conditions, applying the first true condition or default if none match.
---

# Promotion Evaluation Logic

## Purpose
Provide a structured framework for determining applicable promotions by evaluating conditions in a specific order, ensuring all six facts are uniquely assigned across conditions.

## When to Use
When assessing promotions for customer orders based on a set of predefined conditions involving membership status, order channel, subtotal, store-brand items, and order day.

## Inputs / Expected Context
- Six distinct facts (a, b, c, d, e, f) representing order attributes
- Three ordered conditions mapping to promotions
- A default promotion to apply if all conditions fail

## Workflow
1. Evaluate conditions in predefined order
2. For each condition, check if its assigned facts are true
3. Apply the first true condition's promotion
4. If all conditions are false, apply the default promotion
5. Ensure all six facts are uniquely assigned across conditions

## Verification
Confirm that:
- Conditions are evaluated in the specified order
- All six facts are used exactly once across conditions
- The correct promotion is applied based on the first true condition
- Default promotion is applied when no conditions match

## Constraints / Guardrails
- Conditions must be evaluated in the specified sequence
- Each fact must be assigned to exactly one condition
- No condition may reuse facts assigned to other conditions
- Default promotion only applies when all conditions are false

## Output
Applicable promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the first true condition or default rule.
