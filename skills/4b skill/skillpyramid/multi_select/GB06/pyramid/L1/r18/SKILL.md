---
name: multi-select-gb06-r18
description: |
  When to use multi-select-gb06-r18.
---

# Gift Packing Skill for Profile-16

## Applicability
- **a (Tea)**: Required when `gift_wrap` is false and `courier` is true.
- **b (Cookies)**: Required when `gift_wrap` is false and `courier` is true.
- **c (Birthday card)**: Never required.
- **d (Tasting sample)**: Never required.
- **e (Decorative ribbon)**: Never required.
- **f (Extra cushioning pad)**: Never required.
- **x (Brand sticker)**: Untested possibility; evidence rules out based on reward 0 for first pack.
- **y (Coaster)**: Never required.

## Packing and Sealing Procedure
1. [reuse skill: attribute-driven-packing | when: courier is true and gift_wrap is false | provides: packing items based on order attributes]
2. **Seal** only after confirming the box contains exactly one unit of `a` and `b` and no other items.

## Unresolved Uncertainty
- **x (Brand sticker)**: Untested in this profile. Evidence from R18 shows it was packed but not rewarded, suggesting it may be unneeded, but no explicit rule excludes it. Further trajectories are needed to confirm.

## Cited Evidence
- **R18**: Packed `a`, `b`, `x`, `c`, `d`, `e` but failed due to extra items. Rewards for `a` and `b` were 1 (correct), while `x`, `c`, `d`, `e` had 0 (unneeded). Task success was false due to incorrect final box.
