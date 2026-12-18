---
name: multi-select-gb10-r02
description: |
  Gift Packing Skill with Core Gift Wrap Operation
---

[reuse skill: pack-a-b-f-for-gift-wrap | when: gift_wrap is true | provides: a, b, f]

## Gift Packing Skill with Core Gift Wrap Operation

### Applicability Rules
- **a (Tea)**: Required when `member` is true (observed in R02).
- **b (Cookies)**: Required when `first_order` is false (observed in R02).
- **d (Tasting sample)**: Required when `gift_wrap` is false (observed in R02).
- **y (Coaster)**: Required when `member` is true (observed in R02).
- **e (Decorative ribbon)**: Untested possibility; evidence does not confirm or deny its inclusion for `gift_wrap` = false.
- **c (Birthday card)**: Never included when `birthday` = false (R02), but this does not establish a universal rule.
- **f (Extra cushioning)**: Untested; no profile-specific evidence.
- **x (Brand sticker)**: Untested; no profile-specific evidence.

### Packing & Sealing Procedure
1. **Check** if `gift_wrap` is true.
   - If true, **reuse** the `pack-a-b-f-for-gift-wrap` skill to pack `a`, `b`, and `f`.
   - If false, proceed to pack `a` if `member` is true, `b` if `first_order` is false, `d` if `gift_wrap` is false, and `y` if `member` is true.
2. **Seal** the box only after confirming exactly the items specified by the above rules and no others.

### Unresolved Uncertainties
- **e (Decorative ribbon)**: Could be required for `gift_wrap` = true, but no examples confirm this. The absence of `e` in R02 (where `gift_wrap` = false) does not rule out its inclusion in other profiles.
- **c (Birthday card)**: May be required for `birthday` = true, but no examples confirm this. The absence in R02 (where `birthday` = false) does not establish a universal "never" rule.
- **f (Extra cushioning)** and **x (Brand sticker)**: No evidence supports or contradicts their inclusion conditions. They may depend on unobserved attributes or combinations.
