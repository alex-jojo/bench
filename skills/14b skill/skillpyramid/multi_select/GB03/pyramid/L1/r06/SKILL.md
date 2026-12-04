---
name: multi-select-gb03-r06
description: |
  Skill for Profile-21 with conditional item inclusion delegation
---

# Skill for Profile-21

## Purpose
Pack core items (a, b, d) and delegate conditional inclusion of c (Birthday card) and e (Decorative ribbon) to the conditional-inclusion-birthday-ribbon skill.

## When to Use
Triggered by order attributes requiring core items (a, b, d) and potential conditional items (c, e).

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `gift_wrap` (boolean).
- Shelf availability of items `a`, `b`, `d`, `c`, `e`.
- Task context: First-order or returning customer, delivery method (courier/pickup).

## Workflow
1. Pack `a` (Tea), `b` (Cookies), and `d` (Tasting sample) as required by the order.
2. [reuse skill: conditional-inclusion-birthday-ribbon | when: `birthday` or `gift_wrap` is true | provides: conditional inclusion of `c` and `e`]
3. If `courier` is true, consider including `f` (Extra cushioning pad) based on unresolved policy (see Verification).
4. Do not include `x` (Brand sticker) or `y` (Coaster) as no evidence of requirement exists.

## Verification
- Confirm `a`, `b`, and `d` are present in the box.
- Confirm `c` is present if `birthday` is true (via reused skill).
- Confirm `e` is present if `gift_wrap` is true (via reused skill).
- Ensure no extraneous items (e.g., `c` without `birthday`, `e` without `gift_wrap`) are included.
- Verify `f` inclusion when `courier` is true (currently unresolved).

## Constraints / Guardrails
- Only applies to items `a`, `b`, `d`, `f` (unresolved), and delegates `c`/`e` handling.
- Does not handle `first_order` or `member` attributes directly.
- Assumes shelf availability of required items unless explicitly noted.

## Output
Exactly one unit of `a`, `b`, and `d` (if required), plus conditional inclusion of `c` and/or `e` based on order attributes, with no other items.
