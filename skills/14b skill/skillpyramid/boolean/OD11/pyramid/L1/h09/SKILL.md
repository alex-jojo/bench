---
name: OD-od11-h09
description: |
  **Skill for Instance H09**
---

# Skill for Instance H09

## Purpose
Apply "Double points" promotion when the customer's first order is placed via the app, while retaining fallback logic for other conditions

## When to Use
When evaluating promotion eligibility for orders where `a AND c` is true, overriding other conditions

## Inputs / Expected Context
- Order metadata (a, c, d, e, f)
- Promotion conditions hierarchy
- Historical submission records for validation

## Workflow
1. Check if `a AND c` is true. If yes, apply **"Double points"**.
2. [reuse skill: check-merchandise-subtotal-for-cny20-off | when: evaluating "CNY 20 off" promotion | provides: boolean result for subtotal ≥ CNY 200]

## Verification
- Confirm "Double points" is applied when `a AND c` is true (as per H09 trajectory)
- Validate reuse reference correctly delegates to shared subtotal check
- Ensure no conflicting promotions are erroneously applied

## Constraints / Guardrails
- "Double points" takes precedence over other conditions when `a AND c` is true
- Subtotal check (d) is only evaluated when `a AND c` is false
- Does not consider weekend placement (f) or store-brand items (e) for this instance

## Output
Promotion label ("Double points" or fallback result from condition hierarchy)
