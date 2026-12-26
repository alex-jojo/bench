---
name: gb09-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules

Use the instance's recorded evidence to determine required, excluded, and untested items based on order attributes.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

## Item Inclusion Conditions

### Required Items
- **a (Tea)** and **b (Cookies)**: Required when `first_order: true` or `gift_wrap: true`. Confirmed in R04 (first_order: true), R05 (gift_wrap: true), and R08 (first_order: true, gift_wrap: true). Contradictory evidence in R12 (first_order: false, gift_wrap: false) where they were included but task failed.
- **c (Birthday card)**: Required when `gift_wrap: true` and `birthday: true`. Confirmed in R03 (gift_wrap: true, birthday: true) and R19 (gift_wrap: true, birthday: true). Excluded in R04 (birthday: true, gift_wrap: false) and R13 (birthday: true, gift_wrap: false).
- **d (Tasting sample)**: Required when `first_order: true`. Confirmed in R08 (first_order: true) and R15 (first_order: true). Excluded in R12 (first_order: false) where it was included but task failed.
- **e (Decorative ribbon)**: Required when `gift_wrap: true` and `courier: false`. Confirmed in R08 (gift_wrap: true, courier: false). Excluded in R05 (gift_wrap: true, courier: true) and R19 (gift_wrap: true, courier: true) where it was absent despite gift_wrap: true.
- **f (Extra cushioning pad)**: Required when `courier: true`. Confirmed in R01 (courier: true), R18 (courier: true), and R20 (courier: true). Excluded in R05 (courier: false) and R09 (courier: false) where it was absent.

### Excluded Items
- **x (Brand sticker)** and **y (Coaster)**: Excluded in all observed cases. No evidence supports their inclusion under any attribute combinations. Confirmed in R05 (x packed but 0 reward), R12 (x packed but task failed), and R09 (y packed but 0 reward).

### Unresolved Cases
- **a (Tea)** and **b (Cookies)**: Their inclusion when `birthday: true` or `member: true` remains untested. No definitive rule for these conditions.
- **e (Decorative ribbon)**: Whether it is required when `gift_wrap: true` and `courier: true` is unresolved. No evidence confirms or denies this.
- **d (Tasting sample)**: Its inclusion when `member: true` or `birthday: true` is untested. No evidence confirms or denies this.

## Action Guidelines

- Pack items based on the above conditions. Do not include unneeded items (e.g., x, y) or extra copies.
- Seal the box only when it contains exactly one unit of every required item and no other items.
- Reserve one call for sealing. Do not exceed 12 total calls.
