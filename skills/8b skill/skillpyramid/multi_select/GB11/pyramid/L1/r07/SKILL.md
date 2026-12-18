---
name: multi-select-gb11-r07
description: |
  Gift Packing Skill (Provisional) with Conditional Item Inclusion
---

# Gift Packing Skill (Provisional) with Conditional Item Inclusion

## Applicability Rules
- **a (Tea)**: [reuse skill: conditional-item-inclusion | when: courier is true | provides: pack a]
- **b (Cookies)**: [reuse skill: conditional-item-inclusion | when: courier is true | provides: pack b]
- **c (Birthday card)**: Never included in this profile (birthday: false, gift_wrap: false). Unresolved if required for other profiles.
- **d (Tasting sample)**: Not included in this profile. Unresolved if required for other attributes.
- **e (Decorative ribbon)**: Not included in this profile. Unresolved if required for other attributes.
- **f (Extra cushioning pad)**: [reuse skill: conditional-item-inclusion | when: courier is true | provides: pack f]
- **x (Brand sticker)**: Not included in this profile. Unresolved if required for other profiles.
- **y (Coaster)**: Not included in this profile. Unresolved if required for other profiles.

## Packing & Sealing Procedure
1. **Trigger conditional item inclusion** for items `a`, `b`, and `f` when `courier` is true via local reuse references.
2. **Seal** the box only after confirming exactly these items are present through the conditional logic.

## Unresolved Uncertainty
- The inclusion of `a`, `b`, and `f` depends on `courier` being true, but this is untested. Other attributes (e.g., `gift_wrap`, `birthday`) could also influence inclusion, but no evidence exists in this trajectory.
- The absence of `c`, `d`, `e`, `x`, and `y` in this profile does not rule out their inclusion in other profiles with different attribute combinations.
