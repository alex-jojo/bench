---
name: multi-select-gb03-r17
description: |
  Gift Box Packing Skill (Instance: R17) with conditional item inclusion delegation
---

# Gift Box Packing Skill (Instance: R17)

## Purpose
Pack a gift box with required items based on order attributes, delegating conditional inclusion of `c` (Birthday card) and `e` (Decorative ribbon) to a shared logic.

## When to Use
Triggered by order attributes requiring specific item inclusions (e.g., `birthday: true`, `courier: true`).

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `gift_wrap` (boolean), `courier` (boolean), `first_order` (boolean), `member` (boolean).
- Shelf availability of items `a`, `b`, `c`, `d`, `e`, `f`, `x`, `y`.

## Workflow
1. Pack **a (Tea)** and **b (Cookies)** first (rewarded steps).
2. Include **f (Extra cushioning pad)** if `courier` is true.
3. [reuse skill: conditional-inclusion-birthday-ribbon | when: `birthday` or `gift_wrap` is true | provides: conditional inclusion of `c` and `e`]
4. Avoid packing **d (Tasting sample)**, **x (Brand sticker)**, or **y (Coaster)** in this profile.
5. Seal only when the box contains exactly the required items (no extras).

## Verification
- Confirm **a** and **b** are present in all successful attempts.
- Confirm **f** is present when `courier: true`.
- Verify conditional inclusion of `c` (if `birthday: true`) and `e` (if `gift_wrap: true`) via the shared logic.
- Ensure no extraneous items are included.

## Constraints / Guardrails
- Only applies to items `a`, `b`, `f`, and conditionally `c`/`e`.
- Does not handle other attributes like `first_order` or `member`.
- Assumes shelf availability of required items.

## Output
Exactly one unit of `a`, `b`, and `f` (if `courier: true`), plus conditional inclusions of `c` (if `birthday: true`) and/or `e` (if `gift_wrap: true`), with no other items.
