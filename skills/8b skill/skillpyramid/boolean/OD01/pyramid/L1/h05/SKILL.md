---
name: od-od01-h05
description: |
  Applies "CNY 20 off" promotion when the first true condition in the evaluation sequence is fact **d** (subtotal ≥200).
---

# Apply CNY 20 Off Promotion

## Purpose
Applies the "CNY 20 off" promotion when the first true condition in the evaluation sequence is fact **d** (subtotal ≥200).

## When to Use
When the evaluation of conditions d, e, and f (in that order) identifies fact **d** as the first true condition, triggering "CNY 20 off".

## Inputs / Expected Context
- Fact d: Merchandise subtotal before discounts and shipping ≥ CNY 200
- Promotion mapping: Fact **d** directly triggers "CNY 20 off"

## Workflow
1. [reuse skill: evaluate-promotion-conditions | provides: condition evaluation]
2. If the first true condition is **d**, apply "CNY 20 off".
3. If **d** is false, do not apply this promotion (other promotions are handled by separate rules).

## Verification
Confirm "CNY 20 off" is applied when fact **d** is the first true condition in the evaluation sequence.

## Constraints / Guardrails
- Only applies when fact **d** is the first true condition in the sequence
- Cannot be used independently of the promotion mapping rules
- Assumes condition evaluation follows the d → e → f sequence

## Output
The promotion label "CNY 20 off" if fact **d** is the first true condition, otherwise no promotion.
