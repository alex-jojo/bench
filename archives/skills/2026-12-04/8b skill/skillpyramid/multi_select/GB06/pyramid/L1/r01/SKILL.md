---
name: multi-select-gb06-r01
description: |
  Gift Packing Skill (Provisional) with reusable gift wrap rule
---

# Gift Packing Skill (Provisional)

## Applicability Rules
- **a (Tea)**: Required when `first_order` is true (observed in R01). Untested if other attributes (e.g., `courier`) might also trigger it.
- **b (Cookies)**: Required when `first_order` is true (observed in R01). Untested if `gift_wrap` or `member` status could influence it.
- **c (Birthday card)**: Not included in R01 (`birthday` false). May be required when `birthday` is true, but untested. Could also depend on `gift_wrap` or `member`.
- **d (Tasting sample)**: Included in R01 (`courier` true). May be required for `courier` deliveries, but untested. Could also depend on `first_order`.
- **e (Decorative ribbon)**: [reuse skill: gift-wrap-decorative-ribbon | when: evaluating item e | provides: gift wrap condition check]  
- **f (Extra cushioning pad)**: Not included in R01 (`courier` true, `first_order` true). Could be required for `courier` or `first_order`, but untested. May be optional.
- **x (Brand sticker)**: Not included in R01 (`member` false). May be required for `member` status, but untested.
- **y (Coaster)**: Not included in R01 (`first_order` true). Could be required for `first_order`, but untested.

## Packing & Sealing Procedure
1. **Pack items** `a`, `b`, and `d` if `first_order` is true (as observed in R01).  
2. **Use** the gift-wrap-decorative-ribbon rule to determine inclusion of item `e` based on `gift_wrap` status.  
3. **Avoid** packing `c`, `f`, `x`, and `y` unless additional attributes (e.g., `birthday`, `courier`, `member`) are confirmed to trigger their inclusion.  
4. **Seal** the box only after confirming exactly the required items are present (no extra units, no missing items).  

## Unresolved Uncertainty
- The inclusion of `d` (Tasting sample) in R01 (`courier` true) suggests a possible link to `courier`, but this is untested.  
- `f` (Extra cushioning pad) was not packed in R01 despite `courier` and `first_order` being true, so its condition remains unresolved.  
- `c`, `x`, and `y` may depend on attributes not fully observed in this single example.
