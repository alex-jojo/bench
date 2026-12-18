---
name: od-od01-h16
description: |
  Applies "CNY 20 off" promotion when fact f (Saturday) is the first true condition in the evaluation sequence, leveraging shared condition evaluation logic.
---

# OD-od01-h16: Saturday Promotion

## Purpose
Applies the "CNY 20 off" promotion when an order is placed on Saturday (fact f) and it is the first true condition in the evaluation sequence, leveraging shared condition evaluation logic.

## When to Use
When determining promotions for orders placed on weekends (Saturday/Sunday) and fact f is the first true condition in the evaluation sequence.

## Inputs / Expected Context
- Fact f: Order placed on Saturday or Sunday
- Access to shared condition evaluation logic for d, e, f

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: d, e, f facts are available | provides: promotion decision]
2. If the first true condition among d, e, f is fact f, apply "CNY 20 off".
3. If fact f is false but other conditions are true, follow the shared evaluation logic for other promotions.

## Verification
Confirm "CNY 20 off" is applied when fact f is true and no higher-priority conditions (d, e) are met.

## Constraints / Guardrails
- Depends on correct implementation of evaluate-promotion-conditions
- Only applies when fact f is the first true condition in the evaluation sequence
- Cannot override shared condition evaluation logic

## Output
Promotion label "CNY 20 off" when fact f is true and no higher-priority conditions are met
