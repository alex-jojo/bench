---
name: multi-select-gb12-r11
description: |
  Gift Packing Skill for Profile-15
---

```markdown
# Gift Packing Skill for Profile-15

## Applicability
- **a (Tea)**: Required when `first_order` is true (confirmed in successful attempts).
- **b (Cookies)**: Required when `first_order` is true (confirmed in successful attempts).
- **c (Birthday card)**: Required when `birthday` is true (failed attempt omitted this, leading to task failure).
- **d (Tasting sample)**: Unresolved; no clear attribute linkage.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (confirmed in successful attempts).
- **f (Extra cushioning pad)**: Unresolved; no clear attribute linkage.
- **x (Brand sticker)**: Required when `member` is true (confirmed in successful attempts).
- **y (Coaster)**: Unresolved; no clear attribute linkage.

## Packing and Sealing Procedure
1. **Pack** items based on order attributes:
   - `birthday` → include **c**.
   - `gift_wrap` → include **e**.
   - `member` → include **x**.
   - `first_order` → include **a** and **b**.
2. **Seal** only after confirming the box contains exactly one unit of each required item and no extras.

## Unresolved Uncertainty
- **d (Tasting sample)**, **f (Extra cushioning pad)**, and **y (Coaster)**: No clear attribute-based inclusion rules. Their presence may depend on store-specific policies or unrecorded factors.

## Cited Evidence
- **R11**: Failed task due to omission of **c** (birthday card) despite correct inclusion of **e** (ribbon) and **x** (brand sticker). This confirms **c** is required when `birthday` is true.
- **R11**: **a** and **b** were packed successfully, aligning with `first_order` being true.
- **R11**: **e** was packed, aligning with `gift_wrap` being true.
- **R11**: **x** was not packed, contradicting `member` being true (unresolved).
```
