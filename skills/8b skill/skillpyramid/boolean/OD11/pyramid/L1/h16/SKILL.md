---
name: od-od11-h16
description: |
  Applies "No promotion" default when sequential condition evaluation fails, leveraging shared logic for consistency
---

# Promotion Decision for Unmet Conditions

## Purpose
Applies the "No promotion" default when sequential condition evaluation fails, leveraging shared logic for consistency.

## When to Use
When evaluating promotions and all conditions (a-f) are false, triggering the default fallback.

## Inputs / Expected Context
- Conditions a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (Saturday)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f are checked | provides: sequential condition evaluation]
2. Verify default promotion "No promotion" when all conditions are false

## Verification
Confirm default behavior when all conditions (a-f) are false and no promotion is triggered.

## Constraints / Guardrails
- Relies on condition-evaluation-logic for condition checking
- Only applies when all six facts (a-f) are explicitly false
- Maintains strict evaluation order from the shared logic
- Output is strictly "No promotion" for unmet conditions

## Output
"No promotion" when none of the conditions (a-f) are satisfied
