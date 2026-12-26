---
name: multi-select-gb07-r02
description: |
  Gift Packing Skill (Provisional) with Conditional Item Inclusion
---

# Gift Packing Skill (Provisional)

## Applicability Rules
- **c (Birthday card)**: Required when `birthday` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **d (Tasting sample)**: Required when `gift_wrap` is true.
- **a (Tea)**: Required when `gift_wrap` is true.
- **b (Cookies)**: Required when `gift_wrap` is true.

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | item: c | attribute: birthday | value: true]
2. [reuse skill: conditional-item-inclusion | item: e | attribute: gift_wrap | value: true]
3. [reuse skill: conditional-item-inclusion | item: d | attribute: gift_wrap | value: true]
4. [reuse skill: conditional-item-inclusion | item: a | attribute: gift_wrap | value: true]
5. [reuse skill: conditional-item-inclusion | item: b | attribute: gift_wrap | value: true]
6. Seal when box contains exactly the required items (no extras).

## Unresolved Uncertainty
- **a, b, d**: May require `gift_wrap` or other attributes (e.g., `member` or `first_order`), but no conflicting evidence in R02.
- **f, x, y**: No observed inclusion in R02; could be conditional on untested attributes or always excluded.
- **Rule consistency**: No conflicting examples in R02 to rule out alternative conditions (e.g., `member` or `courier` influencing inclusion).
