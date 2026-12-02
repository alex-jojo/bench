---
name: od-od10-h16
description: |
  Apply CNY 20 off promotion when condition d (subtotal ≥ CNY 200) is met first in sequential evaluation
---

# Apply CNY 20 Off Promotion

## Purpose
Determine promotion based on sequential condition evaluation, applying CNY 20 off when condition d is met first.

## When to Use
When selecting a promotion based on ordered conditions with a fallback default.

## Inputs / Expected Context
- Three ordered conditions (d, e, f)
- Default promotion label "No promotion"
- Facts a-f relevant to the conditions

## Workflow
[reuse skill: evaluate-conditions-sequentially | when: conditions are ordered | provides: promotion selection]
1. Evaluate conditions in sequence: d (subtotal ≥ CNY 200) → e (store-brand item) → f (weekend)
2. If d is true, apply "CNY 20 off"
3. If false, check e or f
4. If all false, apply default "No promotion"

## Verification
- Confirm "CNY 20 off" is applied when d is first true
- Validate default is used when all conditions fail

## Constraints / Guardrails
- Conditions must be explicitly ordered as d → e → f
- Default must be "No promotion" for all condition combinations
- Promotion rules are tied to specific conditions

## Output
The promotion label determined by the first true condition or the default
