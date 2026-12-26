---
name: od-od08-h19
description: |
  **Provisional Skill for Instance H19** with reusable condition evaluation
---

# Provisional Skill for Instance H19

## Purpose
Apply the correct promotion based on order facts using a standardized condition evaluation process.

## When to Use
When determining the promotion for an order that may qualify for "Free shipping" based on app placement and subtotal.

## Inputs / Expected Context
- Six boolean facts: a (first order), b (member), c (app order), d (subtotal ≥ CNY200), e (store-brand item), f (weekend order)
- Three ordered conditions:
  1. `c AND d` → "Free shipping"
  2. `e AND a` → "Double points"
  3. `b AND f` → "CNY 20 off"
- Default promotion: "No promotion"

## Workflow
1. [reuse skill: evaluate-conditions-and-apply-promotion | when: evaluating ordered conditions | provides: promotion label]
   - Pass the three conditions and default to the shared evaluation logic
   - The shared skill will check conditions in order and apply the first true one

## Verification
Confirm the promotion matches the first true condition or default, ensuring all six facts are used exactly once across the three conditions.

## Constraints / Guardrails
- Conditions must use unique facts (no overlaps)
- Order of conditions determines priority
- Default applies only if all conditions are false

## Output
The applied promotion label ("Free shipping", "Double points", "CNY 20 off", or "No promotion")
