---
name: multi-select-gb11-r07
description: |
  Gift Packing Skill for Profile-16
---

```markdown
# Gift Packing Skill for Profile-16

## Applicability
- **a (Tea)**: Required when `courier` is true (based on R07, where courier is true and item is included).
- **b (Cookies)**: Required when `courier` is true (R07).
- **c (Birthday card)**: Never required (not included in R07; no evidence of inclusion in other profiles).
- **d (Tasting sample)**: Never required (not included in R07; no evidence of inclusion).
- **e (Decorative ribbon)**: Never required (not included in R07; no evidence of inclusion).
- **f (Extra cushioning pad)**: Required when `courier` is true (R07).
- **x (Brand sticker)**: Never required (not included in R07; no evidence of inclusion).
- **y (Coaster)**: Never required (not included in R07; no evidence of inclusion).

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `f` if `courier` is true.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **Items c, d, e, x, y**: No evidence supports their inclusion in this profile. Their exclusion may be due to attributes not being true (e.g., `birthday` is false), but this is untested.
- **Item a and b**: Their inclusion could also depend on `first_order` being false (since `first_order` is false in R07), but this is not confirmed by the data.
- **Item f**: While tied to `courier` being true in R07, no other profiles are available to confirm this rule.

## Cited Evidence
- **R07**: Successful packing of `a`, `b`, and `f` when `courier` is true. All other items are excluded.
```
