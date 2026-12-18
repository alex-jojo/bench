---
name: promotion-selection-logic
description: |
  Select promotion based on the first true condition in a predefined order, delegating condition-to-promotion mappings to OD-od07-h01.
---

# Promotion Selection Logic

## Purpose
Determine the applicable promotion by evaluating conditions in a specified order, applying the first true condition's associated promotion, and defaulting to "No promotion" if none apply. Delegates condition-to-promotion mappings to OD-od07-h01.

## When to Use
When selecting promotions based on customer order attributes, including membership status, order placement method, merchandise subtotal, store-brand items, and order day.

## Inputs / Expected Context
- Three ordered conditions (a-f) to evaluate.
- A default promotion ("No promotion") if all conditions are false.
[reuse skill: OD-od07-h01 | when: conditions are evaluated | provides: condition-to-promotion mappings]

## Workflow
1. Evaluate the three conditions in the specified order.
2. [reuse skill: OD-od07-h01 | when: conditions are evaluated | provides: condition-to-promotion mappings]
3. If all conditions are false, default to "No promotion".

## Verification
Confirm the promotion aligns with the first true condition's mapping from OD-od07-h01 or the default if no conditions are met.

## Constraints / Guardrails
- Conditions must be evaluated in the exact specified order.
- Promotion mappings are defined externally via OD-od07-h01.
- The default "No promotion" applies only if all conditions are false.

## Output
The selected promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion").
