---
name: Promotion-CNY20off-Conditions
description: |
  Applies "CNY 20 off" promotion using shared condition-evaluation logic with specific condition patterns
---

# Promotion-CNY20off-Conditions

## Purpose
Selects "CNY 20 off" promotion by leveraging shared condition-evaluation logic with condition patterns (a AND c), (b OR d), and (e OR f).

## When to Use
When evaluating promotions for orders that require checking if (a AND c), (b OR d), or (e OR f) is true, using the shared condition-evaluation workflow.

## Inputs / Expected Context
- Customer's order details including membership status (b), subtotal (d), first order (a), app placement (c), store-brand items (e), and weekend placement (f).

## Workflow
1. [reuse skill: Condition-Evaluation-Logic | when: Conditions (a AND c, b OR d, e OR f) | provides: Promotion selection]
2. Return "CNY 20 off" if any condition is met, otherwise return "No promotion" from the shared logic.

## Verification
Confirm promotion application by checking the order's facts against the three conditions in sequence. Validate that the first true condition triggers the "CNY 20 off" label.

## Constraints / Guardrails
- Conditions must be evaluated in strict order; earlier conditions override later ones.
- All six facts (a, b, c, d, e, f) must be used exactly once across the three conditions.
- Cannot apply "CNY 20 off" if none of the conditions are met.

## Output
Promotion label: "CNY 20 off" if any condition is met; "No promotion" if none are met.
