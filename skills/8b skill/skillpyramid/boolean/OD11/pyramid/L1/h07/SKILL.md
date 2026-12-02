---
name: od-od11-h07
description: |
  A specific promotion evaluation case where store-brand item (e) and weekend order (f) trigger "Free shipping", with validation against other conditions to avoid misapplication.
---

# Store-Brand Weekend Promotion

## Purpose
Selects "Free shipping" when both e (store-brand item) and f (weekend) are true, while validating against other conditions to avoid misapplication.

## When to Use
- Orders containing store-brand items
- Orders placed on weekends (Saturday/Sunday)
- When other promotions (e.g., "CNY 20 off") might be confused with this case

## Inputs / Expected Context
- Observations: e (store-brand item), f (weekend), c (app), d (subtotal ≥200)
- Condition order: e > f > d (as per schema prioritization)
- Promotion mapping: e → "Free shipping", f → "Free shipping"

## Workflow
1. [reuse skill: condition-order-prioritization-schema | when: e and f are true | provides: promotion selection]
2. Validate that c (app) is false and d (subtotal) is false to exclude conflicting promotions
3. Confirm "Free shipping" applies when both e and f are true

## Verification
- Confirm "Free shipping" is selected when e and f are true
- Ensure other promotions are excluded when c or d are true
- Validate condition order consistency with schema

## Constraints / Guardrails
- Requires e and f to be true simultaneously
- Conflicts with "CNY 20 off" if d is true
- Must verify c and d to avoid misapplication

## Output
Selected promotion label: "Free shipping"
