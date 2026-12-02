---
name: multi-select-gb10-r05
description: |
  Gift Packing Skill for Profile-03
---

```markdown
# Gift Packing Skill for Profile-03

## Applicability
- **a (Tea)**: Required when `birthday` is true and `member` is true.
- **b (Cookies)**: Required when `birthday` is true and `member` is true.
- **d (Tasting sample)**: Required when `birthday` is true and `member` is true.
- **c (Birthday card)**: Unresolved — not included in this profile, but may depend on untested conditions (e.g., `gift_wrap` or `courier`).
- **e (Decorative ribbon)**: Never required in this profile.
- **f (Extra cushioning pad)**: Never required in this profile.
- **x (Brand sticker)**: Never required in this profile.
- **y (Coaster)**: Never required in this profile.

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `d` if `birthday` is true and `member` is true.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- The inclusion of `c` (Birthday card) is untested. It may depend on `gift_wrap` or `courier` attributes not observed in this profile.
- Other items (`e`, `f`, `x`, `y`) are not required in this profile, but their exclusion could depend on unobserved conditions.

## Evidence
- **R05**: Successful packing of `a`, `b`, `d` with `birthday`=true, `member`=true. Sealing confirmed correct contents.
- **R05**: `c` was not packed, ruling out its inclusion under current attributes.
```
