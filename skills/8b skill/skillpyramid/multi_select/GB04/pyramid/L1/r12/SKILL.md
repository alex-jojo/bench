---
name: multi-select-gb04-r12
description: |
  Gift Packing Skill for Profile-16 with conditional item inclusion
---

# Gift Packing Skill for Profile-16

## Applicability Rules
- **b (Cookies):** Always required. No conditions specified.
- **c (Birthday card):** Required **only if** `birthday` is true. **Tested:** Excluded when `birthday` is false (R12).
- **d (Tasting sample):** Required if `gift_wrap` is true. **Tested:** Included when `gift_wrap` is false (R12), indicating possible error.
- **e (Decorative ribbon):** Required if `gift_wrap` is true. **Tested:** Included when `gift_wrap` is false (R12), indicating possible error.
- **f (Extra cushioning pad):** Required if `courier` is true. **Unresolved:** Not tested in this trajectory.
- **y (Coaster):** Required if `courier` is true. **Tested:** Included when `courier` is true (R12), but task failed, suggesting possible over-inclusion.

## Packing & Sealing Procedure
1. **Always pack:** `b` (Cookies).
2. **Conditionally pack:**  
   [reuse skill: conditional-item-inclusion-based-on-attributes | when: order attributes are known | provides: conditional item inclusion logic]
3. **Avoid packing:** `d`, `e`, `c` when their conditions are false (as in R12).
4. **Seal only when** the box contains exactly the required items and no extras.

## Unresolved Uncertainty
- **Items f, x:** Conditions not tested in this trajectory. May depend on unobserved attributes.
- **Items d, e:** Conflicting evidence: included in R12 (task failed) but not explicitly ruled out by policy.
- **Item y:** Included when `courier` is true, but task failure suggests possible over-inclusion.

## Cited Evidence
- **R12:** Failed task with box containing `b, d, e, y, a, c` despite `birthday=false`, `gift_wrap=false`, and `courier=true`. This rules out `c` and `e` when their conditions are false.
