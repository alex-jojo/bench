---
name: multi-select-gb09-r20
description: |
  Gift Packing Skill for Profile-28 with Reused Courier Cushioning Rule
---

# Gift Packing Skill for Profile-28

## Applicability Rules
- **b (Cookies)**: Required when `gift_wrap` is true and `first_order` is true (confirmed by reward 1 in R20).
- **a (Tea)**: Required when `first_order` is true (confirmed by reward 1 in R20).
- **f (Extra cushioning pad)**: [reuse skill: pack-f-if-courier | when: courier is true | provides: pack f]
- **y (Coaster)**: Possibly required for `gift_wrap` (packed in R20 but rewarded 0, indicating it may be unneeded or a false positive).
- **e (Decorative ribbon)**: Untested; could be required for `gift_wrap` but not confirmed.
- **x (Brand sticker)**: Untested; no evidence for or against inclusion.
- **c (Birthday card)**: Never required (excluded in R20, where `birthday` was false).
- **d (Tasting sample)**: Never required (excluded in R20).

## Packing & Sealing Procedure
1. Pack **b**, **a**, and **f** if `gift_wrap` and `first_order` are true.
2. Pack **y** only if `gift_wrap` is true (unconfirmed necessity).
3. [reuse skill: pack-f-if-courier | when: courier is true | provides: pack f]
4. Avoid packing **c**, **d**, **e**, or **x** unless additional attributes (e.g., `birthday`) are true.
5. Seal only when the box contains exactly the required items (no extras).

## Unresolved Uncertainty
- **y (Coaster)**: Packed in R20 but rewarded 0, suggesting it may be unneeded, but this could reflect a false negative or a policy edge case.
- **e (Ribbon)** and **x (Sticker)**: No evidence in R20 to confirm or rule out their inclusion, though `gift_wrap` might imply **e** is required.
- **d (Tasting sample)**: Never included in any successful box, but no explicit policy excludes it.
