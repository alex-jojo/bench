---
name: od-od12-h02
description: |
  Skill for Future Cases (Instance H02): Evaluates promotion based on sequential condition checks with priority to membership and app usage, reusing atomic condition evaluation.
---

# Skill for Future Cases (Instance H02)

## Purpose
Determine promotion for scenarios where membership (b) or app usage (c) trigger "CNY 20 off" despite subtotal (d) or store-brand (e) conditions being false, using atomic condition evaluation.

## When to Use
When evaluating promotions for orders where membership (b) or app usage (c) are potential triggers, even if subtotal (d) or store-brand (e) conditions are not met.

## Inputs / Expected Context
- Facts a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Predefined condition order: [b, c, a, f, d, e]

## Workflow
1. [reuse skill: Condition-Evaluation-In-Order | when: conditions a-f are known and order [b, c, a, f, d, e] | provides: first true condition result]
2. Determine promotion based on the first true condition:
   - If condition is b → "CNY 20 off"
   - If condition is c → "CNY 20 off"
   - If condition is a → "Double points"
   - If condition is f → "Free shipping"
   - If condition is d → "CNY 20 off"
   - If condition is e → "Free shipping"
   - Default → "No promotion"

## Verification
Confirm "CNY 20 off" is applied when membership (b) or app usage (c) conditions are true, even if subtotal (d) or store-brand (e) are false.

## Constraints / Guardrails
- Conditions must follow the exact order: [b, c, a, f, d, e]
- Only the first true condition determines the promotion
- "CNY 20 off" is explicitly tied to membership (b) or app (c) in this context

## Output
Promotion label: "CNY 20 off" (confirmed for H02), "Double points", "Free shipping", or "No promotion"
