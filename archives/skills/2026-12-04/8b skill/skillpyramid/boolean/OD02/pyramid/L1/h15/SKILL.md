---
name: od-od02-h15
description: |
  Applies promotion based on condition evaluation order by reusing a shared atomic condition-checking skill
---

# Promotion Decision for Condition Evaluation

## Purpose
Applies promotion based on condition evaluation order by reusing a shared atomic condition-checking skill to enforce strict priority enforcement.

## When to Use
When determining promotions for orders with a=1 (first order), c=1 (app channel), and f=1 (weekend) characteristics.

## Inputs / Expected Context
- a: First order status
- c: App channel usage
- f: Weekend order placement
- All six conditions (a, b, c, d, e, f) must be available for complete evaluation

## Workflow
1. [reuse skill: condition-evaluation-order | when: conditions are available | provides: ordered condition checks]
2. Use the first true condition from the evaluation results to determine promotion:
   - If d (subtotal ≥ CNY 200) is true → "CNY 20 off"
   - If e (store-brand item) is true → "Free shipping"
   - If f (weekend) is true → "Free shipping"
   - If a (first order) is true → "Double points"
   - If b (membership) is true → "Double points"
   - If c (app channel) is true → "Double points"
   - If all false → "No promotion"

## Verification
Confirm condition evaluation order is enforced through the shared skill. Validate promotion mapping matches the specified condition-to-promotion rules.

## Constraints / Guardrails
- Relies on condition-evaluation-order to handle condition prioritization
- Requires all six conditions to be available for accurate evaluation
- Cannot override promotion mapping logic
- Only applicable when a=1, c=1, and f=1 (as per original skill scope)
