---
name: multi-select-gb08-r08
description: |
  Skill: Gift Box Packing for Profile-30
---

```markdown
# Skill: Gift Box Packing for Profile-30

## Applicability
- **a (Tea)**: Required when `gift_wrap` is true (packaged in R08).
- **b (Cookies)**: Required when `first_order` is true (packaged in R08).
- **f (Extra cushioning pad)**: Required when `courier` is true (packaged in R08).
- **y (Coaster)**: Required when `gift_wrap` is true (packaged in R08).
- **c (Birthday card)**: **Unconfirmed** (not packed in R08, but `birthday` is false; no evidence for inclusion).
- **d (Tasting sample)**: **Unconfirmed** (not packed in R08; no evidence for inclusion).
- **e (Decorative ribbon)**: **Untested** (not packed in R08; `gift_wrap` is true, but this is not confirmed by evidence).
- **x (Brand sticker)**: **Untested** (not packed in R08; no evidence for inclusion).

## Packing and Sealing Procedure
1. **Pack** `a`, `b`, `f`, and `y` if `gift_wrap` is true, `first_order` is true, and `courier` is true.
2. **Seal** only after confirming the box contains exactly one unit of each required item (based on the profile's attributes).

## Unresolved Uncertainty
- **e (Decorative ribbon)**: May be required for `gift_wrap`, but this is not confirmed by the recorded trajectory (R08) where it was not packed. A successful attempt with `e` would validate its inclusion.
- **c (Birthday card)**: Not required when `birthday` is false (as in this profile), but this is not definitively ruled out by the evidence.
```
