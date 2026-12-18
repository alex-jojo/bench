---
name: multi-select-gb03-r14
description: |
  Gift Packing Skill (Provisional) with conditional item inclusion
---

# Gift Packing Skill (Provisional)

## Applicability Rules
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (R14: included in sealed box).
- **a (Tea)**: Required when `gift_wrap` is true (R14: included in sealed box).
- **b (Cookies)**: Required when `gift_wrap` is true (R14: included in sealed box).
- **d (Tasting sample)**: Required when `gift_wrap` is true (R14: included in sealed box).
- **c (Birthday card)**: Untested; no evidence in R14 (birthday=False, card not included).
- **f (Extra cushioning pad)**: Untested; no evidence in R14 (not included).
- **x (Brand sticker)**: Untested; no evidence in R14 (not included).
- **y (Coaster)**: Untested; no evidence in R14 (not included).

## Packing Procedure
1. [reuse skill: conditional-include-e-f | when: gift_wrap=true or courier=true | provides: conditional inclusion of e and f]
2. When `gift_wrap` is true, pack `a`, `b`, and `d` in any order.
3. Seal the box after adding exactly these items (R14: sealed box contains only these items).

## Unresolved Uncertainty
- **c (Birthday card)**: Could be required for `birthday=True`, but no test case exists for this scenario.
- **f, x, y**: May depend on unobserved attributes (e.g., `member`, `first_order`) or other policies not tested in R14.

## Evidence Cited
- **R14**: `gift_wrap=True` correlates with inclusion of `e`, `a`, `b`, and `d` in the sealed box. No conflicting evidence.  
- **No contradictions**: All packed items in R14 were rewarded (1 point each), and the final box matched the required items.
