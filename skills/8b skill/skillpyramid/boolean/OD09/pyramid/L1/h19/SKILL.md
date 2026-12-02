---
name: od-od09-h19
description: |
  Skill for Instance H19 with condition evaluation delegation
---

# Skill for Instance H19

## Purpose
Applies the "Double points" promotion when fact d (subtotal ≥200) is the first true condition in the evaluation sequence.

## When to Use
When evaluating promotions for instance H19, where fact d directly triggers "Double points" if it is the first true condition.

## Inputs / Expected Context
- Conditions a-f (first order, membership, app, subtotal ≥200, store-brand item, weekend order)
- Promotion mappings: d → "Double points"

## Workflow
[reuse skill: condition-evaluation-sequence | when: conditions a-f | provides: sequential promotion check]
1. The shared sequence evaluates conditions a-f in order and identifies the first true condition.
2. If condition d is the first true condition, apply "Double points" promotion.
3. If all conditions are false, apply the default "No promotion".

## Verification
Confirm "Double points" is applied when fact d is the first true condition, and "No promotion" when all conditions are false.

## Constraints / Guardrails
- Only applies to instance H19's specific promotion mapping (d → "Double points").
- Relies on shared condition evaluation order (a-f).

## Output
The promotion applied based on the first true condition in the evaluation sequence, with d → "Double points".
