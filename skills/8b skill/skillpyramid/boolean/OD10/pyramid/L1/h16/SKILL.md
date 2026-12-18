---
name: od-od10-h16
description: |
  Applies "CNY 20 off" promotion using sequential condition evaluation with a defined default.
---

# CNY 20 Off Promotion Checker

## Purpose
Determine if the "CNY 20 off" promotion applies using sequential condition evaluation with a defined default.

## When to Use
- When merchandise subtotal ≥ CNY 200 (fact d) is the first true condition
- When other conditions (a, e) are also true but do not override d due to order

## Inputs / Expected Context
- Fact d: Merchandise subtotal ≥ CNY 200
- Fact a: First order
- Fact e: Store-brand item
- Default: "No promotion"

## Workflow
[reuse skill: sequential-condition-evaluator | when: "CNY 20 off" promotion | provides: "CNY 20 off"]
1. Evaluate conditions in sequence: d → a → e
2. Apply "CNY 20 off" promotion if d is first true
3. Default to "No promotion" if all conditions fail

## Verification
- Confirm "CNY 20 off" is applied when d is first true
- Validate conditions are evaluated in d → a → e order
- Ensure default behavior works when no conditions are met

## Constraints / Guardrails
- Requires conditions to be explicitly ordered as d → a → e
- Cannot handle condition reordering without explicit specification
- Default must be explicitly defined for all condition combinations

## Output
"CNY 20 off" promotion label when d is first true, otherwise default promotion
