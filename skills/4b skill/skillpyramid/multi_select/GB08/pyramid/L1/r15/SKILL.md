---
name: multi-select-gb08-r15
description: |
  When to use multi-select-gb08-r15.
---

# Gift Packing Skill for Profile-23

## Applicability
- **a (Tea)**: Required when `member` is true.
- **b (Cookies)**: Required when `first_order` is true.
- **c (Birthday card)**: Required when `birthday` is true.
- **f (Extra cushioning pad)**: Required when `courier` is true.
- **d (Tasting sample)**: Not required in this profile; evidence does not confirm inclusion conditions.
- **e (Decorative ribbon)**: Not required in this profile; evidence does not confirm inclusion conditions.
- **x (Brand sticker)**: Not required in this profile; evidence does not confirm inclusion conditions.
- **y (Coaster)**: Not required in this profile; evidence does not confirm inclusion conditions.

## Packing and Sealing Procedure
1. **Pack** items based on the order attributes:
   - If `birthday` is true, pack **c**.
   - If `first_order` is true, pack **b**.
   - If `member` is true, pack **a**.
   - [reuse skill: pack-courier-items | when: courier is true | provides: pack a, b, f]
2. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- The inclusion of **d**, **e**, **x**, and **y** is not determined by the observed profile. These items may be required under different conditions not tested in this trajectory.
- The policy allows for up to two attributes to determine inclusion, but no evidence exists for items not in the successful box.

## Cited Evidence
- **Trajectory R15**: Successful packing of **c**, **b**, **a**, and **f** under `birthday: true`, `member: true`, `first_order: true`, and `courier: true`. Sealing confirmed the box contained exactly these items.
