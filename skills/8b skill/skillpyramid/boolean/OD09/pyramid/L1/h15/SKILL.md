---
name: od-od09-h15
description: |
  Determines promotion for app-based store-brand item orders using shared condition evaluation
---

# Promotion Decision for App Store-Brand Orders

## Purpose
Applies the correct promotion when a customer orders via the app (c) and includes a store-brand item (e), using the shared condition evaluation workflow.

## When to Use
When evaluating promotions for orders that meet the criteria of being placed via the app (c) and containing a store-brand item (e), with subtotal <200 (d false).

## Inputs / Expected Context
- Conditions a-f (first order, membership, app, subtotal ≥200, store-brand item, weekend)
- Feedback ruling out "Free shipping"
- Ambiguous promotion between "Double points" and "CNY 20 off"

## Workflow
1. [reuse skill: condition-evaluation-sequence | when: conditions a-f are checked in order | provides: promotion decision]
2. Confirm promotion matches the first true condition in the evaluation sequence. Validate that conditions are checked in the specified order.

## Verification
Confirm promotion matches the first true condition in the evaluation sequence. Validate that conditions are checked in the specified order.

## Constraints / Guardrails
- Must use the shared condition-evaluation-sequence skill for consistent logic
- Cannot override the default "No promotion" without explicit condition truth
- Feedback about "Free shipping" being ruled out must be respected

## Output
The promotion applied based on the first true condition in the evaluation sequence (either "Double points", "CNY 20 off", or "No promotion")
