---
name: od-od09-h14
description: |
  Applies "CNY 20 off" promotion when fact d is the first true condition in the evaluation sequence
---

# CNY 20 Off Promotion Rule

## Purpose
Applies the "CNY 20 off" promotion when the subtotal meets the threshold and is evaluated first in the condition sequence.

## When to Use
When fact d (subtotal ≥200) is the first true condition in the evaluation sequence, triggering the "CNY 20 off" promotion.

## Inputs / Expected Context
- Fact d (subtotal ≥200)
- Condition evaluation sequence (via reuse)

## Workflow
[reuse skill: condition-evaluation-sequence | when: fact d is first true condition | provides: promotion decision]
If the first true condition in the sequence is fact d, apply "CNY 20 off" promotion.

## Verification
Confirm "CNY 20 off" is applied when fact d is true and all prior conditions (a-e) are false.

## Constraints / Guardrails
- Depends on correct condition ordering in the evaluation sequence
- Only applies when fact d is the first true condition
- Requires proper subtotal calculation context

## Output
"CNY 20 off" promotion when fact d is the first true condition in the evaluation sequence
