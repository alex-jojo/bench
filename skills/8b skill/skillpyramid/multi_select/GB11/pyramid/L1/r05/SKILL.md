---
name: multi-select-gb11-r05
description: |
  Gift Packing Skill (Provisional) with conditional item inclusion via reusable logic
---

# Gift Packing Skill (Provisional)

## Applicability Rules
- **Item b (Cookies)**: Required when `first_order` is true.
- **Item f (Extra cushioning pad)**: Required when `first_order` is true.
- **Item d (Tasting sample)**: Required when `first_order` is true.
- **Item a (Tea)**: Required when `member` is true.
- **Item c (Birthday card)**: Excluded when `gift_wrap` is false.
- **Item e (Decorative ribbon)**: Conditional dependency on `gift_wrap` or `birthday`.
- **Item x (Brand sticker)**: Conditional dependency on `courier` or `first_order`.
- **Item y (Coaster)**: Conditional dependency on `member` or `first_order`.

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack item b]
2. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack item f]
3. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack item d]
4. [reuse skill: conditional-item-inclusion | when: member is true | provides: pack item a]
5. Seal only after confirming all required items are included (no extra items).

## Unresolved Uncertainty
- **Birthday card (c)**: Not included in R05 despite `birthday` being true. Could depend on `gift_wrap` or other attributes not tested.
- **Decorative ribbon (e)**: Absent in R05 with `gift_wrap` false, but no evidence to confirm exclusion rules.
- **Brand sticker (x)**: Absent in R05 with `courier` true; may or may not be required.
- **Coaster (y)**: Absent in R05 with `first_order` true; may or may not be required.

## Evidence Cited
- **R05**: Successful box contains `b`, `f`, `d`, `a` under `first_order` true, `member` true, `gift_wrap` false, `courier` true. Excluded items `c`, `e`, `x`, `y` suggest possible conditional rules not yet validated.
