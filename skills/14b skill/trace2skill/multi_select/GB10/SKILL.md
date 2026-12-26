# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Apply these attribute-based rules:
- **c (Birthday card)** is required when `birthday=true`.
- **f (Extra cushioning pad)** is required when `courier=true`.
- **y (Coaster)** is never required under any order profile.
- **a (Tea)** and **b (Cookies)** are required when `member=true` and `first_order=false`.
- **d (Tasting sample)** is required when `courier=false`.
- **e (Decorative ribbon)** is required only when `gift_wrap=true`.
- **x (Brand sticker)** is excluded when `member=false`, `first_order=true`, `gift_wrap=true`, and `courier=true`.

See [applicability evidence](references/applicability-evidence.md) for detailed attribute mappings.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.


1. Verify order attributes (birthday, member, first_order, courier, gift_wrap) against item inclusion rules.
2. Pack required items using `pack(item)` strictly according to the conditions in [applicability evidence](references/applicability-evidence.md).
3. Avoid adding items not explicitly required by the rules.
4. Seal the box only when all required items are included and no extras.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Detailed conditions for item inclusion based on order attributes.
---
# Applicability Evidence for Item Inclusion

## Item Rules

| Item | Condition | Source |
|------|-----------|--------|
| a (Tea) | member: true AND first_order: false | R02 success (rewarded pack) |
| b (Cookies) | member: true AND first_order: false | R02 success (rewarded pack) |
| c (Birthday card) | birthday: true | R01, R03 success |
| d (Tasting sample) | courier: false | R02 success (rewarded pack) |
| e (Decorative ribbon) | gift_wrap: true | R09 failure analysis |
| f (Extra cushioning pad) | courier: true | R01 error analysis |
| x (Brand sticker) | NOT (member: false AND first_order: true AND gift_wrap: true AND courier: true) | R03 failure analysis |
| y (Coaster) | Excluded under all conditions | R01 error analysis |

## First Order Special Cases

When `first_order=true`, the following may apply:
- **e (Decorative ribbon)** is required if `gift_wrap=true`.
- **d (Tasting sample)** is included if `member=false` and `courier=true`.

## Reward Anomalies

- In R07, `pack(a)` earned 1 reward but was not required. This suggests the reward system may not perfectly align with actual requirements. Always prioritize explicit rules over reward signals.

