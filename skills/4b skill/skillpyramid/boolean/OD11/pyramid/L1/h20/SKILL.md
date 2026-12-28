---
name: OD-od11-h20
description: |
  The promotion is determined by evaluating three conditions in sequence. If none apply, the default "No promotion" is used. The conditions are:
---

# OD-od11-h20

## Purpose
Determine the applicable promotion based on order conditions and defaults.

## When to Use
- For orders requiring sequential condition evaluation
- When determining promotion applicability

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: Order placed via app
- d: Subtotal ≥ CNY 200
- e: Store-brand item included
- f: Order placed on weekend

## Workflow
1. Evaluate "Double points" condition: a and b
2. Evaluate "Free shipping" condition: d and e
3. Evaluate "CNY 20 off" condition: [reuse skill: cny-20-off-store-brand | when: d and e | provides: CNY 20 off]
4. If none apply, apply default "No promotion"

## Verification
- Confirm conditions are evaluated in order
- Verify reuse reference correctly applies when d and e are true
- Ensure default is applied when all conditions fail

## Constraints / Guardrails
- Conditions must be evaluated in sequence
- "CNY 20 off" only applies when d and e are true
- Higher-priority conditions (e.g., "Double points") override lower ones

## Output
Applicable promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion")
