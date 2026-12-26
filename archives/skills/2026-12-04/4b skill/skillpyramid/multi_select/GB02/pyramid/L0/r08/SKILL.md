---
name: multi-select-gb02-r08
description: |
  Gift Packing Skill: Profile-03
---

```markdown
# Gift Packing Skill: Profile-03

## Applicability
- **a (Tea)**: Required if `member` is true (confirmed in R08).
- **b (Cookies)**: Required if `member` is true (confirmed in R08).
- **c (Birthday card)**: Required if `birthday` is true (confirmed in R08).
- **d (Tasting sample)**: Unresolved; no evidence in R08.
- **e (Decorative ribbon)**: Unresolved; no evidence in R08.
- **f (Extra cushioning pad)**: Unresolved; no evidence in R08.
- **x (Brand sticker)**: Unresolved; no evidence in R08.
- **y (Coaster)**: Unresolved; no evidence in R08.

## Packing & Sealing Procedure
1. **Pack** items `a`, `b`, and `c` if `birthday` is true and `member` is true.
2. **Seal** when the box contains exactly one unit of each required item (confirmed in R08).

## Unresolved Uncertainty
- Items **d, e, f, x, y** are not included in the successful box (R08). Their inclusion depends on untested attributes (e.g., `gift_wrap`, `courier`, or combinations of `birthday`/`member`). No evidence rules them out definitively.
- The policy allows for items to be required based on up to two attributes, but the example only confirms conditions for `a`, `b`, and `c`.

## Cited Evidence
- **R08**: Successful box includes `a`, `b`, `c` under `birthday: true`, `member: true`. Sealing confirms correct packing. No evidence for other items.
```
