---
name: OD-od08-h18
description: |
  Applies "CNY 20 off" promotion based on order day, with reuse of "Double points" logic for condition checks.
---

# OD-od08-h18: CNY 20 off Promotion

## Purpose
Applies "CNY 20 off" promotion when order is placed on Saturday, with integration of shared "Double points" condition logic.

## When to Use
- When the order is placed on Saturday (fact f)
- When none of the "Double points" conditions (store-brand item, member+subtotal, first-order+app) are met

## Inputs / Expected Context
- Order details: a (first order), b (member), c (app), d (subtotal), e (store-brand item), f (order day)

## Workflow
1. [reuse skill: apply-double-points-based-on-conditions | when: any of the three conditions (e, b+d, a+c) are met | provides: "Double points" promotion]
2. If "Double points" is not applied, check if the order was placed on Saturday (fact f). If true, apply "CNY 20 off".
3. If none of the above, apply "No promotion".

## Verification
- Confirm "Double points" logic is correctly delegated to the shared skill.
- Validate "CNY 20 off" is applied only when Saturday condition is met and other conditions fail.
- Ensure all six facts are used across the workflow.

## Constraints / Guardrails
- "Double points" logic must be evaluated first.
- "CNY 20 off" is only applied when Saturday condition is true and other conditions fail.
- Default to "No promotion" if neither promotion applies.

## Output
"CNY 20 off" if Saturday condition is met and other conditions fail; otherwise "No promotion".
