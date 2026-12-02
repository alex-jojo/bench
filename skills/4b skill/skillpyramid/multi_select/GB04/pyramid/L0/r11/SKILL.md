---
name: multi-select-gb04-r11
description: |
  Skill: Gift Packing for Profile-22
---

```markdown
### Skill: Gift Packing for Profile-22

**Applicability:**
- **a (Tea):** Required if `first_order` is true.
- **b (Cookies):** Required if `first_order` is true.
- **d (Tasting sample):** Required if `courier` is true.
- **c (Birthday card):** Not required if `birthday` is false.
- **e (Decorative ribbon):** Not required if `gift_wrap` is false.
- **f (Extra cushioning pad):** Not required in this profile.
- **x (Brand sticker):** Not required in this profile.
- **y (Coaster):** Not required in this profile.

**Packing and Sealing Procedure:**
1. Pack `a`, `b`, and `d` based on `first_order` and `courier` attributes.
2. Seal the box only after confirming the box contains exactly these three items and no others.

**Unresolved Uncertainty:**
- The inclusion of `x` (Brand sticker) or `y` (Coaster) may depend on untested attributes like `member` or `gift_wrap`, which are not confirmed in this profile.
- The role of `member` (true) in this profile is unclear, as no item related to membership is included.
- The absence of `e` (Ribbon) despite `gift_wrap` being false may be due to policy constraints not explicitly tied to `gift_wrap`.

**Cited Evidence:**
- **R11 (Success):** Box contains `a`, `b`, `d` when `first_order` = true, `courier` = true, `birthday` = false, `gift_wrap` = false. No other items are packed, confirming the inclusion rules for `a`, `b`, and `d`.
- **Unconfirmed Possibility:** `x` or `y` could be required if `member` or `gift_wrap` were true, but this is not validated in this profile.
```
