---
name: multi-select-gb12-r02
description: |
  Gift Packing Skill (Provisional) with Conditional Item Inclusion
---

# Gift Packing Skill (Provisional) with Conditional Item Inclusion

## Applicability Rules
- **d (Tasting sample)**: Required if `first_order` and `gift_wrap` are both true. (Observed in R02: first_order=true, gift_wrap=true)
- **e (Decorative ribbon)**: Required if `gift_wrap` is true. (Observed in R02: gift_wrap=true)
- **a (Tea)**: Required if `member` is true. (Observed in R02: member=true)
- **b (Cookies)**: Required if `member` is true. (Observed in R02: member=true)
- **c (Birthday card)**: Required if `birthday` is true. (Untested; not observed in R02)
- **x (Brand sticker)**: No observed condition. May be required under untested scenarios (e.g., `courier`=true).
- **y (Coaster)**: No observed condition. May be required under untested scenarios (e.g., `courier`=true).

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion-based-on-order-attributes | when: member is true | provides: a (Tea), b (Cookies)]
2. [reuse skill: conditional-item-inclusion-based-on-order-attributes | when: first_order is true | provides: d (Tasting sample)]
3. [reuse skill: conditional-item-inclusion-based-on-order-attributes | when: gift_wrap is true | provides: e (Decorative ribbon)]
4. Seal the box only after including all required items (no extras, no omissions).

## Unresolved Uncertainty
- **x** and **y** may depend on untested attributes (e.g., `courier` or `first_order`). 
- **c** is not included in R02 (`birthday`=false), but its inclusion could depend on other conditions not yet observed.
- **a** and **b** might require additional attributes (e.g., `first_order`) in other scenarios.
