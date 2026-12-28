---
name: multi-select-gb12-r13
description: |
  When to use multi-select-gb12-r13.
---

# Gift Packing Skill: Birthday and Gift Wrap Requirements

## Applicability
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (confirmed in R13).
- **c (Birthday card)**: Required when `birthday` is true (confirmed in R13).
- **a (Tea)**: Required when `gift_wrap` is true (observed in R13).
- **b (Cookies)**: Required when `gift_wrap` is true (observed in R13).
- **d (Tasting sample)**: Never required (not included in any sealed box).
- **f (Extra cushioning pad)**: Never required (not included in any sealed box).
- **x (Brand sticker)**: Never required (not included in any sealed box).
- **y (Coaster)**: Never required (not included in any sealed box).

## Packing and Sealing Procedure
1. [reuse skill: attribute-based-item-selection-and-sealing | when: checking order attributes | provides: item selection and sealing]
2. **Seal** the box only after including exactly one unit of each required item (e, c, a, b) and no others.

## Unresolved Uncertainty
- **a (Tea)** and **b (Cookies)**: Their inclusion depends on `gift_wrap` being true, but the policy does not explicitly link these items to `gift_wrap`. Alternative explanations include they may be part of the gift regardless of attributes, though this is untested in other trajectories.
- **d (Tasting sample)**: Not required in this profile, but its absence in all sealed boxes suggests it is never required, though this could be an exception.
