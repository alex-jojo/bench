---
name: od-od01-h13
description: |
  Determines promotion based on app usage and subtotal, then falls back to CNY 20 off condition check.
---

# OD-od01-h13 Promotion Check

## Purpose
Applies the "CNY 20 off" promotion if the order is placed through the app (c) and the subtotal is at least CNY 200 (d). If these conditions are not met, it evaluates the CNY 20 off conditions using the dedicated condition-check skill.

## When to Use
- When evaluating promotions for orders placed through the app (c) with subtotal ≥ CNY 200 (d).
- When the initial conditions are not met, fall back to checking other CNY 20 off conditions via the dedicated skill.

## Inputs / Expected Context
- Order facts: `c` (app usage), `d` (subtotal ≥ CNY 200), `e` (store-brand item), `f` (Saturday/Sunday).
- Condition evaluation order: `c AND d` first, then `cny-20-off-promotion-condition-check`.

## Workflow
1. Check if `c` (app usage) AND `d` (subtotal ≥ CNY 200) are both true. If yes, apply "CNY 20 off".
2. If the above condition is not met, evaluate the CNY 20 off conditions using the `cny-20-off-promotion-condition-check` skill.

## Verification
- Confirm "CNY 20 off" is applied when `c` and `d` are true.
- Ensure the dedicated condition-check skill is used when `c` and `d` are false.

## Constraints / Guardrails
- The initial condition (`c AND d`) is checked first.
- Falls back to the dedicated condition-check skill if the initial condition is not met.

## Output
- "CNY 20 off" if `c` and `d` are true or the condition-check skill returns a match.
- "No promotion" if all conditions are false.

[reuse skill: cny-20-off-promotion-condition-check | when: c AND d is false | provides: CNY 20 off promotion check]
