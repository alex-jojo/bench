---
name: od-od11-h19
description: |
  Applies the condition-order-prioritization-schema to determine promotions based on a=1, b=1, c=1 conditions
---

# Promotion Evaluation for a=1, b=1, c=1

## Purpose
Selects "Double points" promotion when first order (a=1), member (b=1), and app purchase (c=1) conditions are met.

## When to Use
- When evaluating promotions for customers with a=1, b=1, c=1
- When conditions a, b, c must override other factors

## Inputs / Expected Context
- Observations: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Condition order: a > b > c > d > e > f
- Promotion mapping: a → "Double points", d → "CNY 20 off", f → "Free shipping"

## Workflow
1. [reuse skill: condition-order-prioritization-schema | when: a=1, b=1, c=1 | provides: promotion selection]
2. Validate that "Double points" is selected when a, b, c are true
3. Confirm "Free shipping" is ruled out when f=0
4. Use "No promotion" default if all conditions fail

## Verification
- Confirm "Double points" applies when a=1, b=1, c=1
- Ensure other promotions are excluded when conditions are false
- Validate condition order prioritization

## Constraints / Guardrails
- Requires exact condition values (a=1, b=1, c=1)
- Cannot override schema's default fallback
- Only applies to specific condition combinations

## Output
Selected promotion label from: ["Double points", "CNY 20 off", "Free shipping", "No promotion"]
