---
name: od-od09-h17
description: |
  Determines promotion based on condition order evaluation using shared logic.
---

# Promotion Decision Maker

## Purpose
Selects the applicable promotion by leveraging shared condition evaluation logic to prioritize promotions based on ordered conditions.

## When to Use
When determining promotions for orders with store-brand items (e), subtotal ≥ CNY 200 (d), and app placement (c), using shared condition-checking workflow.

## Inputs / Expected Context
- Order facts: store-brand item (e), subtotal ≥ CNY 200 (d), app placement (c)
- Default promotion: "No promotion" if no conditions are met

## Workflow
1. [reuse skill: condition-order-evaluator | when: c, d, e | provides: first true condition's promotion]
2. If all conditions fail, apply default promotion "No promotion"

## Verification
Confirm promotion selection follows condition priority rules, with "No promotion" only when all conditions fail.

## Constraints / Guardrails
- Relies on external promotion-to-condition mapping
- Conditions must be evaluated in the specified order
- Does not handle promotion eligibility checks beyond condition matching

## Output
The promotion applied based on the first true condition or the default
