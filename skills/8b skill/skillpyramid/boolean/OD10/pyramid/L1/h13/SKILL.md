---
name: od-od10-h13
description: |
  Determines promotion for first-time app orders using sequential condition evaluation
---

# Promotion Determiner for First-Time App Orders

## Purpose
Identify the applicable promotion for customers placing their first order via the app by evaluating conditions in sequence.

## When to Use
- When determining promotions for first-time app orders
- When conditions include first order status, app usage, and subtotal/store-brand item checks
- When default promotion behavior is required

## Inputs / Expected Context
- `a` (first order)
- `c` (app placement)
- `d` (subtotal ≥200)
- `e` (store-brand item)
- `f` (Saturday/Sunday)
- Default promotion: "No promotion"

## Workflow
1. [reuse skill: sequential-condition-evaluator | when: conditions are evaluated | provides: promotion]
   - Conditions: 
     1. `a AND c` → "Double points"
     2. `d OR e` → "Free shipping"
     3. `f` → "CNY 20 off"
   - Default: "No promotion"
2. Return the promotion label determined by the first true condition

## Verification
- Confirm "Double points" is applied when `a` and `c` are true
- Validate other promotions are only applied if prior conditions fail
- Ensure default is used when all conditions are false

## Constraints / Guardrails
- Requires explicit condition ordering
- Conditions must use distinct facts
- Cannot handle overlapping fact usage
- Default must be specified for all scenarios

## Output
The promotion label determined by the first true condition or the default
