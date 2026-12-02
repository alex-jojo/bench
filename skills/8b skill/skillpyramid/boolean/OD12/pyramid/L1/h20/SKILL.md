---
name: od-od12-h20
description: |
  Determines promotion based on condition evaluation logic for "CNY 20 off" promotion, with "Double points" as the fallback when conditions are not met.
---

# Promotion Determination for Order h20

## Purpose
Evaluate conditions using the shared "CNY 20 off" promotion logic and apply "Double points" as the default promotion if no conditions are met.

## When to Use
When determining promotion eligibility for an order that includes conditions related to app placement (c), store-brand items (e), and weekend orders (f).

## Inputs / Expected Context
- Membership status (`b`)
- Order placement method (`c`)
- Merchandise subtotal (`d`)
- Store-brand item presence (`e`)
- Weekend order (`f`)

## Workflow
1. [reuse skill: condition-evaluation-cny20off | when: evaluate b, c, d | provides: promotion eligibility]
2. If the shared evaluation returns "CNY 20 off", apply that promotion.
3. If the shared evaluation returns "No promotion", apply "Double points" as the default.
4. Store-brand items (`e`) and weekend orders (`f`) are not evaluated in this logic unless explicitly structured in higher-priority conditions.

## Verification
Confirm the promotion is "CNY 20 off" when any of the first three conditions (b, c, d) are true, and "Double points" when all are false.

## Constraints / Guardrails
- Conditions must be evaluated using the shared logic for consistency.
- Store-brand items (`e`) and weekend orders (`f`) are not part of the shared condition evaluation.
- This skill only handles promotion determination based on the shared logic; other promotions are managed separately.

## Output
Promotion label: "CNY 20 off" if any of the first three conditions are true; otherwise "Double points".
