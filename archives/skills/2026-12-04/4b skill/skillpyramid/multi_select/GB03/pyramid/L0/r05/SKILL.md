---
name: multi-select-gb03-r05
description: |
  Skill: Gift Packing for Birthday Orders with Gift Wrap
---

```markdown
### Skill: Gift Packing for Birthday Orders with Gift Wrap

#### Applicability
- **a (Tea)**: Required when `first_order` is true.
- **b (Cookies)**: Required when `gift_wrap` is true.
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Required when `first_order` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Not required in this profile.
- **x (Brand sticker)**: Not required in this profile.
- **y (Coaster)**: Not required in this profile.

#### Packing and Sealing Procedure
1. **Pack** items based on the order attributes:
   - If `birthday` is true, include **c (Birthday card)**.
   - If `gift_wrap` is true, include **e (Decorative ribbon)**, **b (Cookies)**.
   - If `first_order` is true, include **a (Tea)**, **d (Tasting sample)**.
2. **Seal** the box once all required items are packed (no extra items).

#### Unresolved Uncertainty
- **b (Cookies)** and **d (Tasting sample)** may be required for other attributes not explicitly tested in this profile. 
- **f (Extra cushioning pad)** and **x (Brand sticker)** are not included in this case, but their inclusion may depend on unobserved attributes (e.g., `member` or `courier`).
- The policy allows for up to two attributes to determine inclusion, but this profile only tests `birthday`, `gift_wrap`, and `first_order`.
```
