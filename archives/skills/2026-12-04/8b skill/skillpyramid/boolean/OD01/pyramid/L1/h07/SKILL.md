---
name: od-od01-h07
description: |
  Determines promotion for first-time members by checking CNY 20 off conditions first, then applying Double points if eligible.
---

# Double Points Promotion Check

## Purpose
Applies "Double points" promotion when a customer has no prior orders (a) and is a member (b). Falls back to CNY 20 off conditions if applicable, otherwise defaults to "No promotion".

## When to Use
- When evaluating promotions for first-time members (a) with no prior orders.
- When CNY 20 off conditions (e, d, f) need to be checked first.

## Inputs / Expected Context
- Order facts: `a` (first order), `b` (member), `e` (store-brand item), `d` (subtotal ≥ CNY 200), `f` (Saturday/Sunday).
- Reuse: cny-20-off-promotion-condition-check for sequential e → d → f evaluation.

## Workflow
1. [reuse skill: cny-20-off-promotion-condition-check | when: e, d, f | provides: CNY 20 off eligibility]
2. If CNY 20 off promotion is not applied, check if `a` (first order) and `b` (member) are both true.
3. If both conditions are true, apply "Double points".
4. If none of the conditions are met, default to "No promotion".

## Verification
- Confirm "Double points" is applied when `a` and `b` are true and CNY 20 off conditions are false.
- Ensure "No promotion" is selected when all conditions (e, d, f, a, b) are false.

## Constraints / Guardrails
- Relies on cny-20-off-promotion-condition-check for condition ordering and exclusivity.
- Only evaluates `a` and `b` after confirming CNY 20 off conditions are not met.

## Output
- "Double points" if `a` and `b` are true and CNY 20 off conditions are false.
- "No promotion" if all conditions are false.
