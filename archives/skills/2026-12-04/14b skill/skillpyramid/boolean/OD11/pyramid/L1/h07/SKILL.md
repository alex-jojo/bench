---
name: OD-od11-h07
description: |
  **Provisional Skill for Instance H07** with delegated subtotal check
---

# Provisional Skill for Instance H07

## Purpose
Determine promotion eligibility for orders with store-brand items placed on weekends, while delegating subtotal validation to a shared atomic skill

## When to Use
When evaluating promotion conditions for orders that include a store-brand item (fact **e**) and were placed on a weekend (fact **f**)

## Inputs / Expected Context
- Order facts: **e** (store-brand item), **f** (weekend placement)
- Delegated subtotal check result from `check-merchandise-subtotal-for-cny20-off`

## Workflow
1. [reuse skill: check-merchandise-subtotal-for-cny20-off | when: evaluating promotion conditions | provides: subtotal ≥ CNY 200 check]
2. If facts **e** (store-brand item) and **f** (weekend) are both true, explicitly exclude "CNY 20 off" as the promotion
3. For other cases, follow default promotion evaluation logic

## Verification
- Confirm subtotal check result is correctly retrieved from the shared skill
- Validate exclusion of "CNY 20 off" when **e** and **f** are true
- Ensure fallback to default promotion logic when conditions are not met

## Constraints / Guardrails
- Delegates merchandise subtotal check to `check-merchandise-subtotal-for-cny20-off` skill
- Maintains original restriction: "CNY 20 off" is excluded when **e** and **f** are true
- Does not handle membership status or channel checks directly

## Output
Promotion eligibility determination with explicit exclusion of "CNY 20 off" for store-brand weekend orders
