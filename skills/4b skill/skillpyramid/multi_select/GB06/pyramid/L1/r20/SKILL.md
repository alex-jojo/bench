---
name: multi-select-gb06-r20
description: |
  When to use multi-select-gb06-r20.
---

# Gift Packing Skill for Profile-09

## Applicability
- **a (Tea)**: Required when `gift_wrap` is true.
- **b (Cookies)**: Required when `gift_wrap` is true.
- **c (Birthday card)**: Required when `birthday` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **d (Tasting sample)**: Never required.
- **f (Extra cushioning pad)**: Never required.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Packing and Sealing Procedure
1. [reuse skill: attribute-driven-packing | when: gift_wrap is true and birthday is true | provides: pack a, b, c, e]
2. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Unresolved Uncertainties
- **Items d, f, x, y**: No evidence confirms their inclusion or exclusion. They may be required under untested conditions (e.g., `member` or `first_order` attributes), but no recorded cases support this.
- **Items a and b**: Their inclusion is tied to `gift_wrap`, but no explicit attribute links them to the policy. They may be required for all orders regardless of attributes.

## Evidence Cited
- **Trajectory R20**: Successful packing of `a`, `b`, `c`, and `e` when `birthday` and `gift_wrap` are true. Sealing confirms correctness.
- **Contrast with other profiles**: No other trajectories provide evidence for `a` and `b` beyond `gift_wrap` being true.
