---
name: multi-select-gb10-r08
description: |
  Skill: Gift Packing for Profile with `birthday: false`, `member: true`, `first_order: true`, `gift_wrap: false`, `courier: true`
---

```markdown
### Skill: Gift Packing for Profile with `birthday: false`, `member: true`, `first_order: true`, `gift_wrap: false`, `courier: true`

**Applicability:**
- **a (Tea):** Required when `first_order: true` (confirmed in R08).
- **b (Cookies):** Required when `first_order: true` (confirmed in R08).
- **d (Tasting sample):** Required when `first_order: true` (confirmed in R08).
- **f (Extra cushioning pad):** Required when `courier: true` (confirmed in R08).
- **c (Birthday card):** Excluded when `birthday: false` (confirmed in R08).
- **e (Decorative ribbon):** Excluded when `gift_wrap: false` (confirmed in R08).
- **x (Brand sticker):** Unresolved; not included in R08 despite `member: true` (possible untested possibility).
- **y (Coaster):** Unresolved; not included in R08 (possible untested possibility).

**Packing and Sealing Procedure:**
1. Pack items **a, b, d, f** based on `first_order: true` and `courier: true`.
2. Seal the box only after confirming exactly one unit of each required item is present.

**Unresolved Uncertainties:**
- **x (Brand sticker):** May be required for `member: true` in other profiles, but not confirmed in R08.
- **y (Coaster):** No attribute in R08 directly links to its inclusion/exclusion; remains untested.

**Evidence:**
- R08's successful box includes **a, b, d, f** and excludes **c, e, x, y**. 
- **c** is excluded due to `birthday: false`, **e** is excluded due to `gift_wrap: false`.
- **x** and **y** are untested in this profile, as their inclusion depends on attributes not observed in R08.
```
