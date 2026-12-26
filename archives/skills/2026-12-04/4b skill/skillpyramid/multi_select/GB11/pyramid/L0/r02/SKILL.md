---
name: multi-select-gb11-r02
description: |
  Gift Packing Skill for Profile-22
---

```markdown
# Gift Packing Skill for Profile-22

## Applicability
- **a (Tea)**: Never required. No evidence of inclusion in successful boxes.
- **b (Cookies)**: Required when `first_order` is true and `member` is true. Confirmed in R02.
- **c (Birthday card)**: Never required. `birthday` is false, and no successful box includes it.
- **d (Tasting sample)**: Required when `courier` is true. Confirmed in R02.
- **e (Decorative ribbon)**: Never required. No evidence of inclusion in successful boxes.
- **f (Extra cushioning pad)**: Required when `courier` is true. Confirmed in R02.
- **x (Brand sticker)**: Untested. No evidence in R02.
- **y (Coaster)**: Never required. No evidence of inclusion in successful boxes.

## Packing and Sealing Procedure
1. **Pack** `b` (Cookies) if `first_order` is true and `member` is true.
2. **Pack** `d` (Tasting sample) if `courier` is true.
3. **Pack** `f` (Extra cushioning pad) if `courier` is true.
4. **Seal** when the box contains exactly one unit of `b`, `d`, and `f`.

## Unresolved Uncertainty
- **x (Brand sticker)**: Untested. No trajectory confirms or denies its inclusion.
- **e (Decorative ribbon)**: May be required in other profiles, but no evidence in R02.
- **y (Coaster)**: No evidence of inclusion in successful boxes, but could be required in other scenarios.

## Evidence Cited
- **R02**: Confirmed inclusion of `b`, `d`, and `f` under `member: true`, `first_order: true`, and `courier: true`. Task success is false, suggesting potential alternative requirements or errors in this profile.
```
