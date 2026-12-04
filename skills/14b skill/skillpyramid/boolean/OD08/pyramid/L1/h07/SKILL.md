---
name: od-od08-h07
description: |
  **Skill for Instance H07 using shared evaluation logic**
---

# Evaluate Conditions for H07 Promotion

## Purpose
Determine the correct promotion for Instance H07 by defining conditions and delegating evaluation to shared logic.

## When to Use
When processing orders for Instance H07, where the first condition prioritizes store-brand items and subtotal thresholds.

## Inputs / Expected Context
- Six boolean facts: a (first order), b (member), c (app order), d (subtotal ≥ CNY200), e (store-brand item), f (weekend order)
- Default promotion: "No promotion"

## Workflow
1. Define three ordered conditions:
   - Condition 1: (d AND e) → "CNY 20 off"
   - Condition 2: (b AND c) → "Double points"
   - Condition 3: f → "Free shipping"
2. [reuse skill: evaluate-conditions-and-apply-promotion | when: evaluating promotions | provides: promotion label]
3. Output the promotion label returned by the shared evaluation logic.

## Verification
Confirm that "CNY 20 off" is applied when both d and e are true, overriding other conditions like b and c.

## Constraints / Guardrails
- Conditions must use unique facts (d and e in Condition 1, b and c in Condition 2, f in Condition 3).
- Order of conditions is critical for correct promotion override.
- All six facts must be consumed exactly once across the three conditions (enforced by shared logic).

## Output
Promotion label ("CNY 20 off", "Double points", "Free shipping", or "No promotion").
