---
name: multi-select-gb07-r17
description: |
  Gift Box Packing with Reused Conditional Logic for Items c, e, f
---

# Gift Box Packing with Conditional Item Handling

## Purpose
Pack a gift box with items a (Tea) and b (Cookies) based on observed patterns, while reusing a shared capability to conditionally include items c, e, or f based on order attributes.

## When to Use
For orders requiring items a and b based on observed patterns (e.g., `first_order=true` or `birthday=true`), and when order attributes `birthday`, `gift_wrap`, or `courier` are true.

## Inputs / Expected Context
- Order slip with attributes: `birthday` (bool), `gift_wrap` (bool), `courier` (bool), `first_order` (bool)
- Shelf items: a (Tea), b (Cookies), c (Birthday card), e (Decorative ribbon), f (Extra cushioning pad)

## Workflow
1. [reuse skill: conditional-item-pack | when: birthday, gift_wrap, or courier attributes are true | provides: item c, e, or f packing based on conditions]
2. Add `a` (Tea) **only if** `first_order=true` or `birthday=true` (based on observed patterns).
3. Add `b` (Cookies) **only if** `birthday=true` or `member=true` (based on observed patterns).
4. Seal the box **only** when it contains exactly the required items (as per observed success in R17).  

## Verification
- Items c, e, and f are present only when their corresponding attributes (birthday, gift_wrap, courier) are true (verified via reused skill).
- Items a and b are present based on observed patterns (`first_order` or `birthday` for a, `birthday` or `member` for b) and require further validation for definitive rules.

## Constraints / Guardrails
- Do not pack items d, x, y, or extra copies of any item.
- Only one unit of each required item is allowed.
- Do not add items a or b unless explicitly justified by observed patterns.

## Output
A box containing exactly one unit of items c, e, or f (as per order attributes), and items a and b if their inclusion aligns with observed patterns (`first_order=true`, `birthday=true`, or `member=true`).
