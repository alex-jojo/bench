---
name: multi-select-gb12-r20
description: |
  Skill: Gift Packing for Order Profile with `gift_wrap: true`, `courier: true`, and `first_order: true`
---

```markdown
### Skill: Gift Packing for Order Profile with `gift_wrap: true`, `courier: true`, and `first_order: true`

**Applicability:**
- **e (Decorative ribbon):** Required when `gift_wrap` is true (for wrapping the gift).
- **x (Brand sticker):** Required when `courier` is true (for courier delivery).
- **f (Extra cushioning pad):** Required when `first_order` is true (for first-time customers).
- **b (Cookies):** Not required (untested possibility; no evidence links it to any attribute).
- **d (Tasting sample):** Not required (untested possibility; no evidence links it to any attribute).
- **a (Tea), c (Birthday card), y (Coaster):** Never required (evidence rules them out).

**Packing and Sealing Procedure:**
1. **Pack** `e`, `x`, and `f` based on the order attributes (`gift_wrap`, `courier`, `first_order`).
2. **Seal** only after confirming the box contains exactly one unit of each required item (e, x, f) and no others.

**Unresolved Uncertainty:**
- **b (Cookies)** and **d (Tasting sample)** may be required in other profiles but are untested here. No evidence supports their inclusion in this specific order profile.
- **c (Birthday card)** is never required (birthday is false in this profile).
```
