---
name: multi-select-gb11-r12
description: |
  Provisional Gift-Packing Skill
---

### Provisional Gift-Packing Skill

#### Applicability Rules
- **Item `a` (Tea)**: Included when `birthday` is **true** (observed in R12). Uncertainty: Not tested for other combinations (e.g., `birthday` + `first_order`).
- **Item `b` (Cookies)**: Included when `first_order` is **true** (observed in R12). Uncertainty: No evidence for exclusion in other cases.
- **Item `d` (Tasting sample)**: Included when `courier` is **true** (observed in R12). Uncertainty: No data on exclusion if `courier` is false.
- **Item `f` (Extra cushioning pad)**: Included when `courier` is **true** (observed in R12). Uncertainty: No data on exclusion if `courier` is false.
- **Item `c` (Birthday card)**: Not included in R12 despite `birthday` being **true**. Uncertainty: May require additional conditions (e.g., `gift_wrap`).
- **Item `e` (Decorative ribbon)**: Not included in R12 (with `gift_wrap` false). Uncertainty: Possibly required only if `gift_wrap` is **true**.
- **Items `x` (Brand sticker) and `y` (Coaster)**: Not included in R12. No evidence for inclusion under any tested conditions.

#### Packing and Sealing Procedure
1. Pack items according to the observed conditions (e.g., `a`, `b`, `d`, `f` in R12).
2. Seal the box when all required items are included **and no unneeded items** are present.
3. Reserve one call for sealing; do not exceed 12 total calls.

#### Unresolved Uncertainty
- **Item `c` (Birthday card)**: No evidence confirms or rules out inclusion when `birthday` is true without `gift_wrap`.
- **Item `e` (Decorative ribbon)**: No evidence confirms inclusion conditions (e.g., `gift_wrap`).
- **Items `x` and `y`**: No evidence for inclusion under any tested conditions. May require further data.

**Cited Trajectory**: R12 (successful task with `birthday`, `first_order`, `courier` true).
