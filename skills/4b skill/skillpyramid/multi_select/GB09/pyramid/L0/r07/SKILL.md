---
name: multi-select-gb09-r07
description: |
  Gift Packing Skill for Profile-12
---

```markdown
# Gift Packing Skill for Profile-12

## Applicability
- **a (Tea)**: Required if `first_order` is true (always required)
- **b (Cookies)**: Required if `first_order` is true (always required)
- **c (Birthday card)**: **Not required** (evidence rules this out; included in R07 but task_success is false)
- **d (Tasting sample)**: Required if `gift_wrap` is true (tested in R07, included)
- **e (Decorative ribbon)**: **Unverified** (not included in R07; untested possibility)
- **f (Extra cushioning pad)**: Required if `gift_wrap` is true (tested in R07, included)
- **x (Brand sticker)**: **Not required** (no evidence in R07)
- **y (Coaster)**: Required if `gift_wrap` is true (tested in R07, included)

## Packing and Sealing Procedure
1. **Pack** `a`, `b`, `d`, `f`, and `y` if `gift_wrap` is true and `first_order` is true.
2. **Do not pack** `c` (birthday card) if `birthday` is false.
3. **Do not pack** `x` (brand sticker) unless explicitly required by policy (untested).
4. **Seal** only after confirming the box contains exactly one unit of each required item and no extras.

## Unresolved Uncertainty
- **e (Decorative ribbon)**: Not included in R07, but `gift_wrap` is true. Evidence does not confirm or rule this out definitively. Further trajectories are needed to validate its inclusion.
- **x (Brand sticker)**: No evidence in R07 to determine its inclusion. Policy may vary based on unobserved attributes.
```
