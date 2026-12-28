---
name: multi-select-gb10-r16
description: |
  Gift Packing Skill for Profile-23
---

```markdown
# Gift Packing Skill for Profile-23

## Applicability
- **a (Tea)**: Required when `first_order` is true.
- **b (Cookies)**: Required when `first_order` is true.
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Required when `courier` is true.
- **e (Decorative ribbon)**: Never required.
- **f (Extra cushioning pad)**: Never required.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Packing and Sealing Procedure
1. **Pack** items based on the order attributes:
   - If `first_order` is true, pack **a (Tea)** and **b (Cookies)**.
   - If `birthday` is true, pack **c (Birthday card)**.
   - If `courier` is true, pack **d (Tasting sample)**.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **Item d (Tasting sample)**: The recorded attempt included it, but its inclusion may depend on `courier` being true. No conflicting evidence exists to rule this out definitively.
- **Item y (Coaster)**: Not packed in any recorded attempt, but no evidence confirms it is never required. Could be required in specific scenarios not observed here.
```
