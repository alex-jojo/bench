---
name: PROMOTION-EVALUATION-SEQUENTIAL-CONDITIONS
description: |
  Determines the applicable promotion by evaluating three sequential conditions based on unique customer facts, defaulting to "No promotion" if none are met.
---

# Promotion Evaluation Based on Sequential Conditions

## Purpose
Applies promotions by evaluating three conditions in order, each using distinct customer facts, and defaults to "No promotion" when none are satisfied.

## When to Use
When a promotion decision requires checking three conditions in sequence, each using unique facts (a, b, c, d, e, f), with a fallback to "No promotion" if all conditions fail.

## Inputs / Expected Context
- Customer facts: a (first order), b (membership), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend)
- Three conditions (each using unique fact combinations)
- Default promotion: "No promotion"

## Workflow
1. Evaluate Condition 1 (e.g., a AND b) in sequence.
2. If true, apply the promotion associated with this condition.
3. If false, evaluate Condition 2 (e.g., c AND d).
4. If true, apply the promotion associated with this condition.
5. If false, evaluate Condition 3 (e.g., e AND f).
6. If true, apply the promotion associated with this condition.
7. If all conditions are false, apply the default "No promotion".

## Verification
- Confirm the first true condition in the sequence matches the applied promotion.
- Validate that all six facts are used exactly once across the three conditions.
- Ensure the default applies only when no conditions are met.

## Constraints / Guardrails
- Conditions must use distinct facts (no overlapping facts between conditions).
- Evaluation order strictly follows the sequence provided.
- Default applies only when all three conditions are false.

## Output
The promotion applied based on the first true condition (e.g., "Double points", "CNY 20 off", "Free shipping") or "No promotion" if none are met.
