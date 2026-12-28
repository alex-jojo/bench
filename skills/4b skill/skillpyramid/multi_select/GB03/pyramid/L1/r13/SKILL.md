---
name: multi-select-gb03-r13
description: |
  Pack and seal a birthday gift with gift wrap, including the birthday card.
---

# Pack and Seal for Birthday Gift with Gift Wrap

## Purpose
A reusable capability to pack and seal a birthday gift with gift wrap, including the required birthday card.

## When to Use
- When the order has `birthday: true` and `gift_wrap: true`.

## Inputs / Expected Context
- `birthday`: Boolean value indicating if the order is for a birthday.
- `gift_wrap`: Boolean value (optional, but relevant for other conditions).
- `member`: Boolean value (optional, but relevant for other conditions).
- `first_order`: Boolean value (optional, but relevant for other conditions).

## Workflow
1. [reuse skill: pack-birthday-card-on-birthday | when: birthday: true | provides: pack c (Birthday card)].
2. If `gift_wrap` is true, pack **a (Tea)**, **b (Cookies)**, **d (Tasting sample)**, and **e (Decorative ribbon)**.
3. Seal the box only after all required items are packed once. Do not include **x (Brand sticker)** or **y (Coaster)**.

## Verification
- Confirm the box contains exactly one unit of **c (Birthday card)** when `birthday` is true.
- Ensure **c (Birthday card)** is not present when `birthday` is false.
- Confirm **a, b, d, e** are packed only when `gift_wrap` is true and `birthday` is true.
- Ensure **x** and **y** are not included in the sealed box.

## Constraints / Guardrails
- Only applies when `birthday` is true and `gift_wrap` is true.
- Does not interfere with other packing rules (e.g., `member`, `first_order`).
- Assumes no conflicting conditions override this rule.
- Assumes `gift_wrap` is true when applicable.

## Output
A box containing exactly one unit of **c (Birthday card)**, **a (Tea)**, **b (Cookies)**, **d (Tasting sample)**, and **e (Decorative ribbon)** when `birthday` is true and `gift_wrap` is true. No other items are included.
