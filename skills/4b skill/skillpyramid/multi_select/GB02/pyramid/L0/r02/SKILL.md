---
name: multi-select-gb02-r02
description: |
  Skill: Gift Packing Based on Order Attributes
---

```markdown
### Skill: Gift Packing Based on Order Attributes

#### Applicability
- **a (Tea)**: Required when `birthday` is true.
- **b (Cookies)**: Required when `first_order` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `courier` is true.
- **c (Birthday card)**: Not required in this profile; unresolved uncertainty.
- **x (Brand sticker)**: Not required in this profile; unresolved uncertainty.
- **y (Coaster)**: Not required in this profile; unresolved uncertainty.

#### Packing and Sealing Procedure
1. **Pack** items based on the following conditions:
   - If `birthday` is true, pack `a`.
   - If `first_order` is true, pack `b`.
   - If `gift_wrap` is true, pack `e`.
   - If `courier` is true, pack `f`.
2. **Seal** the box once it contains exactly one unit of each required item and no others.

#### Unresolved Uncertainty
- **c (Birthday card)**: Not included in the successful box for this profile. May require additional conditions (e.g., `gift_wrap` and `birthday` together) or be optional.
- **x (Brand sticker)** and **y (Coaster)**: Not included in the example. Their inclusion depends on unobserved attributes or store-specific policies.

#### Evidence
- **R02**: Successful sealing with `a`, `b`, `e`, `f` when `birthday`, `first_order`, `gift_wrap`, and `courier` are true. No evidence for `c`, `x`, or `y` in this profile.
```
