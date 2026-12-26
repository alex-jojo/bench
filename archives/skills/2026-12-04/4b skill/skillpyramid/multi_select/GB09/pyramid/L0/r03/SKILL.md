---
name: multi-select-gb09-r03
description: |
  Gift Packing Skill for Profile-25
---

```markdown
# Gift Packing Skill for Profile-25

## Applicability
- **a (Tea)**: Untested possibility (included in successful box but no attribute rules apply).
- **b (Cookies)**: Untested possibility (included in successful box but no attribute rules apply).
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Never required (not included in successful box, no evidence of inclusion).
- **e (Decorative ribbon)**: Never required (not included in successful box, no evidence of inclusion).
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true.
- **x (Brand sticker)**: Never required (not included in successful box, no evidence of inclusion).
- **y (Coaster)**: Never required (not included in successful box, no evidence of inclusion).

## Packing and Sealing Procedure
1. **Pack items** based on the following rules:
   - If `birthday` is true, include **c**.
   - If `gift_wrap` is true, include **f**.
2. **Seal** the box only when it contains exactly one unit of each required item and no others. Use `seal()` once the box meets this condition.

## Unresolved Uncertainty
- **a** and **b** are included in the successful box but no attribute rules explain their inclusion. They may be required under untested conditions or optional.
- **e** and **x** are not included in the successful box, but their absence does not rule out future inclusion under specific scenarios.

## Evidence Cited
- **R03**: Successful box includes **c**, **f**, **a**, and **b**. **e**, **x**, and **y** are excluded. The inclusion of **a** and **b** is unexplained by order attributes.
```
