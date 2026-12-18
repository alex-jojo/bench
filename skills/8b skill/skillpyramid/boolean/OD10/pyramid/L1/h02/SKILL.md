---
name: od-od10-h02
description: |
  Determines promotion based on store-brand item (e) or weekend order (f) using sequential condition evaluation.
---

# Store Brand or Weekend Promotion Checker

## Purpose
Identify promotions based on store-brand items (e) or weekend orders (f) using ordered condition checks.

## When to Use
- When promotions depend on store-brand items (e) or weekend orders (f)
- When conditions must be evaluated in a specified priority order
- When default behavior is required for unmatched cases

## Inputs / Expected Context
- Order facts: a (first order), b (member status), c (app placement), d (subtotal ≥200), e (store-brand), f (weekend)
- Promotion options: "CNY 20 off", "Free shipping", "No promotion"

## Workflow
[reuse skill: sequential-condition-evaluator | when: "evaluate conditions" | provides: "ordered promotion selection"]
1. Conditions to evaluate in priority order: e (store-brand item), f (Saturday/Sunday), d (subtotal ≥200)
2. Default promotion: "No promotion"
3. Apply first true condition's promotion

## Verification
- Confirm "CNY 20 off" applies for store-brand items (e)
- Validate "Free shipping" triggers for weekend orders (f)
- Ensure "No promotion" defaults when none of e/f/d are met

## Constraints / Guardrails
- Conditions must use distinct facts (e, f, d)
- Cannot handle overlapping fact usage
- Requires explicit condition ordering

## Output
Promotion label determined by first true condition (e/f/d) or default "No promotion"
