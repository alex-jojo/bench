---
name: multi-select-gb01-r04
description: |
  Gift Packing Skill for Profile-11
---

```markdown
# Gift Packing Skill for Profile-11

## Applicability
- **c (Birthday card)**: Required when `birthday` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **a (Tea)**: Required when `gift_wrap` is true and `member` is true.
- **b (Cookies)**: Required when `gift_wrap` is true and `member` is true.
- **d (Tasting sample)**: Unresolved; no clear attribute correlation.
- **f (Extra cushioning pad)**: Unresolved; no clear attribute correlation.
- **x (Brand sticker)**: Unresolved; no clear attribute correlation.
- **y (Coaster)**: Unresolved; no clear attribute correlation.

## Packing and Sealing Procedure
1. **Pack items based on attributes**:
   - If `birthday` is true, include `c`.
   - If `gift_wrap` is true, include `e`, `a`, and `b` (when `member` is true).
2. **Seal** only after confirming the box contains exactly one unit of each required item and no extras.

## Unresolved Uncertainty
- **d, f, x, y**: No clear inclusion rules derived from this trajectory. These items may depend on unobserved attributes or require further evidence.
- **a and b**: Their inclusion is tied to `gift_wrap` and `member` in this case, but this rule is untested in other scenarios.

## Evidence Cited
- **R04**: The box included `c`, `a`, and `b` but excluded `e` (required for `gift_wrap` = true), leading to a failed task. This confirms `e` is required when `gift_wrap` is true.
```
