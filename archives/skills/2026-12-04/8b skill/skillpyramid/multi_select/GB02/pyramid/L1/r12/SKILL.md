---
name: multi-select-gb02-r12
description: |
  Gift Packing Skill for Profile-20 with shared tea/cookies inclusion
---

# Gift Packing Skill for Profile-20

## Applicability Rules
- **a (Tea)**: Always required (delegated to shared skill)
- **b (Cookies)**: Always required (delegated to shared skill)
- **f (Extra cushioning pad)**: Always required.
- **y (Coaster)**: Required if `first_order` is true.
- **c (Birthday card)**: Never required (excluded in this profile).
- **d (Tasting sample)**: Never required (excluded in this profile).
- **e (Decorative ribbon)**: Never required (excluded in this profile).
- **x (Brand sticker)**: Never required (excluded in this profile).

## Packing Procedure
1. [reuse skill: always-pack-tea-and-cookies | when: any | provides: a and b]
2. Pack `f` (Extra cushioning pad)
3. If `first_order` is true, pack `y` (Coaster)
4. Seal the box

## Unresolved Uncertainty
- **Item `y` (Coaster)**: While included in this profile's successful attempt (R12), its inclusion may depend on `first_order` being true. No other trajectories confirm or refute this.
- **Item `f` (Extra cushioning pad)**: Always required, but no explicit rule links it to attributes. Its inclusion in R12 aligns with the policy's "at most two attributes" constraint.

## Evidence
- **Trajectory R12**: The box contained `y`, `f`, `a`, and `b` when `first_order` was true and `gift_wrap` was false. The task failed, but the packed items align with the inferred rules. No other items were included, and no errors were flagged during packing. The failure likely stems from missing a required item not identified in this profile.
