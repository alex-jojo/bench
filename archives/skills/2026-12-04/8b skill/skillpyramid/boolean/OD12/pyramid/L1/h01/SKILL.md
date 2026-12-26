---
name: OD-od12-h01
description: |
  Determines promotion based on condition evaluation using shared logic for "CNY 20 off" and first-order eligibility.
---

# Promotion Determination for OD-od12-h01

## Purpose
Evaluate promotion eligibility by reusing shared condition logic for "CNY 20 off" and checking first-order eligibility.

## When to Use
When determining promotions for orders meeting conditions **a** (first order), **b** (member), **c** (app), and **d** (subtotal ≥ CNY 200), with **e** (store-brand) and **f** (weekend) false.

## Inputs / Expected Context
- Membership status (`b`)
- Order placement method (`c`)
- Merchandise subtotal (`d`)
- First order status (`a`)

## Workflow
1. [reuse skill: condition-evaluation-cny20off | when: b, c, d | provides: CNY 20 off eligibility]
2. If "CNY 20 off" is applicable, apply it.
3. Else, check if the order is a first order (`a`). If true, apply "Double points".
4. Else, default to "No promotion".

## Verification
Confirm "CNY 20 off" applies when any of **b**, **c**, or **d** are true. Validate "Double points" for **a** if no higher-priority promotion applies.

## Constraints / Guardrails
- Reuse shared logic for **b**, **c**, **d**; handle **a** separately.
- Store-brand items (**e**) and weekend orders (**f**) are excluded from evaluation.
- Feedback rules out "Free shipping" (condition **c**) as incorrect.

## Output
Promotion label: "CNY 20 off" (via shared logic), "Double points" (if first order), or "No promotion".
