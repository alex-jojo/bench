---
name: od-od11-h05
description: |
  Applies "CNY 20 off" promotion when the first true condition in sequential evaluation is d
---

## Purpose
Applies the "CNY 20 off" promotion when the first true condition in the evaluation sequence is fact d (subtotal ≥ CNY 200).

## When to Use
When the first true condition in the evaluation sequence is fact d, triggering the "CNY 20 off" promotion.

## Inputs / Expected Context
- Conditions a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (Saturday)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f are evaluated in order | provides: first true condition]
2. If the first true condition is d, apply "CNY 20 off"
3. Else, default to "No promotion"

## Verification
Confirm that the promotion "CNY 20 off" is applied when the first true condition is d, and "No promotion" otherwise.

## Constraints / Guardrails
- Conditions must be evaluated in the order a → b → c → d → e → f
- Promotion is only "CNY 20 off" if d is the first true condition

## Output
The promotion label based on the first true condition (d → "CNY 20 off", else "No promotion")
