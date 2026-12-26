---
name: multi-select-gb03-r06
description: |
  Gift Packing Skill for Profile-21
---

```markdown
# Gift Packing Skill for Profile-21

## Applicability
- **a (Tea)**: Required when `first_order` is true.
- **b (Cookies)**: Required when `first_order` is true.
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Required when `courier` is true.
- **e (Decorative ribbon)**: Unresolved (not included in any observed successful box).
- **f (Extra cushioning pad)**: Unresolved (not included in any observed successful box).
- **x (Brand sticker)**: Unresolved (not included in any observed successful box).
- **y (Coaster)**: Unresolved (not included in any observed successful box).

## Packing and Sealing Procedure
1. **Pack** items based on the order attributes:
   - If `birthday` is true, pack **c**.
   - If `first_order` is true, pack **a** and **b**.
   - If `courier` is true, pack **d**.
2. **Seal** the box only after all required items are packed (one unit each), with no extras.

## Unresolved Uncertainty
- **e, f, x, y**: No evidence from the recorded attempt confirms their inclusion or exclusion. They may be required under untested conditions (e.g., `member` or `gift_wrap` attributes), but the single recorded episode does not provide sufficient data to determine this.

## Cited Evidence
- **R06**: The sealed box included **a, b, c, d** when `birthday`, `first_order`, and `courier` were true. Task success was false, suggesting potential conflicts or untested rules (e.g., `d` might not be required, or other items might be needed). No further data is available to resolve this ambiguity.
```
