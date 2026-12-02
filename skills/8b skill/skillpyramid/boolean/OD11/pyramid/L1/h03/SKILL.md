---
name: od-od11-h03
description: |
  Applies the default "No promotion" label when all prioritized conditions are false, using the standardized condition-evaluation workflow.
---

# Order Promotion Evaluation (No Promotion Case)

## Purpose
Applies the default promotion when none of the prioritized conditions are met, using the standardized condition-evaluation workflow.

## When to Use
- All three conditions in the evaluation sequence are false
- The order meets facts a (first order) and f (weekend) but these are not part of the first condition
- No other conditions (d, e, b, c) are satisfied

## Inputs / Expected Context
- Observations: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Condition order: [condition1, condition2, condition3] (specific sequence unknown)
- Promotion mapping: condition1 → "Double points", condition2 → "CNY 20 off", condition3 → "Free shipping"
- Default promotion: "No promotion"

## Workflow
1. [reuse skill: condition-order-prioritization-schema | when: conditions evaluated | provides: promotion selection]
2. Confirm all three conditions are false through feedback analysis
3. Apply default promotion "No promotion" as fallback
4. Verify conditions a and f were true but not part of the first condition

## Verification
- Confirm all three conditions are explicitly false
- Ensure default promotion is selected when no conditions apply
- Validate that facts a and f exist but were not part of the first condition

## Constraints / Guardrails
- Must use all six facts exactly once across conditions
- Default must be distinct from condition mappings
- Conditions must follow the specified order
- Feedback must rule out all condition possibilities

## Output
" No promotion " (with space padding for label matching)
