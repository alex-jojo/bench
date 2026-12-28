---
name: multi-select-gb02-r05
description: |
  Gift Packing Skill for Profile-16
---

```markdown
# Gift Packing Skill for Profile-16

## Applicability
- **a (Tea)**: Required if `first_order` is false (confirmed in R05).
- **b (Cookies)**: Required if `first_order` is false (confirmed in R05).
- **c (Birthday card)**: Required if `birthday` is true (excluded in R05 due to `birthday`: false).
- **d (Tasting sample)**: Never required (not included in R05; no attributes trigger it).
- **e (Decorative ribbon)**: Never required (not included in R05; no attributes trigger it).
- **f (Extra cushioning pad)**: Required if `courier` is true (included in R05 due to `courier`: true).
- **x (Brand sticker)**: Never required (not included in R05; `member` is false).
- **y (Coaster)**: Never required (not included in R05; `first_order` is false).

## Packing and Sealing Procedure
1. **Pack** `a` if `first_order` is false.
2. **Pack** `b` if `first_order` is false.
3. **Pack** `f` if `courier` is true.
4. **Seal** the box only after all required items are packed (no extra items).

## Unresolved Uncertainty
- **a** and **b** may also depend on `courier` or `gift_wrap`, but no evidence confirms this in R05. 
- **d**, **e**, **x**, and **y** are not required in this profile, but their inclusion could depend on untested attributes (e.g., `member` or `gift_wrap`).

## Cited Evidence
- **R05**: `courier`: true → `f` included. `first_order`: false → `a` and `b` included. `birthday`: false → `c` excluded.
```
