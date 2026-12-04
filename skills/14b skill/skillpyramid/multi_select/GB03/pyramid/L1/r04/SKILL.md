---
name: multi-select-gb03-r04
description: |
  Provisional Skill for Gift Packing with Reused Conditional Logic
---

# Provisional Skill for Gift Packing

## Purpose
Provisionally pack gift items based on order attributes, delegating birthday/gift-wrap conditions to a shared skill.

## When to Use
Triggered by gift packing tasks with unspecified or partial inclusion rules, particularly when `birthday` or `gift_wrap` attributes are present.

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `gift_wrap` (boolean), `courier` (boolean)
- Shelf availability of items `a`, `b`, `c`, `e`, `f`, `d`, `x`, `y`
- Task-specific rules for default items (e.g., `a`, `b`)

## Workflow
1. [reuse skill: conditional-inclusion-birthday-ribbon | when: `birthday` or `gift_wrap` is true | provides: conditional inclusion of `c` and `e`]
2. Pack **f** (Extra cushioning pad) if `courier` is true.
3. Pack **a** (Tea) and **b** (Cookies) provisionally (pending further data validation).
4. Seal the box only when all required items are included (per policy).

## Verification
- Confirm `c` is present when `birthday` is true (via reused skill).
- Confirm `e` is present when `gift_wrap` is true (via reused skill).
- Confirm `f` is included if `courier` is true.
- Ensure `a` and `b` are packed as per provisional rules.
- Ensure no extraneous items are included.

## Constraints / Guardrails
- Relies on `conditional-inclusion-birthday-ribbon` for `c` and `e` logic.
- Does not handle `first_order` or `member` interactions.
- Assumes shelf availability of required items.
- Provisional rules for `a` and `b` may require further validation.

## Output
A gift box containing:
- `c` (if `birthday`: true)
- `e` (if `gift_wrap`: true)
- `f` (if `courier`: true)
- `a` and `b` (provisionally)
With no extraneous items and sealed only when all required items are present.
