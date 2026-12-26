# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store:

### Conditional item requirements
- **a (Tea)**: Required when `first_order: true` OR `member: true` AND `gift_wrap: true` OR `birthday: true` AND `gift_wrap: true`
- **b (Cookies)**: Required when `first_order: true` OR `member: true` AND `gift_wrap: true` OR `birthday: true` AND `gift_wrap: true`
- **c (Birthday card)**: Required when `birthday: true` (excluded if `first_order: true` AND `gift_wrap: true`)
- **d (Tasting sample)**: Required when `first_order: true` (excluded if `first_order: true` AND `gift_wrap: true` AND `member: true`)
- **e (Decorative ribbon)**: Required when `gift_wrap: true`
- **f (Extra cushioning pad)**: Required when `courier: true`
- **x (Brand sticker)**: Required when `member: true` (excluded if `gift_wrap: false` AND `birthday: false`)
- **y (Coaster)**: Never required under any conditions

Refer to [applicability-evidence.md](references/applicability-evidence.md) for detailed exceptions (e.g., d excluded in R14 when first_order/member/gift_wrap all true).

## Procedure

1. Verify order attributes (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`) against inclusion rules.
2. Check item-specific conditions (e.g., include e only if gift_wrap: true, exclude c if first_order: true AND gift_wrap: true despite birthday: true).
3. Pack exactly one unit of each required item (e.g., include a/b/d when first_order: true, exclude y regardless of attributes).
4. Seal the box only when all required items are present and no unneeded items are added. Refer to [applicability-evidence.md](references/applicability-evidence.md) for profile-specific exceptions.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Evidence-based conditions for item inclusion
---
# Applicability Evidence

## Profile-25 (R15)
When `birthday=true` and `gift_wrap=true`, include: a, b, c, e

## Profile-16 (R16)
When `first_order=true` and `gift_wrap=true`, include: a, b, d, e; exclude c even if `birthday=true`

## Profile-20 (R20)
When `first_order=true` and `member=true`, include: a, b, d

## Profile-12 (R12)
When `member=true` and `gift_wrap=false`, exclude x unless `birthday=true`

## Profile-14 (R14)
When `first_order=true` and `member=true` and `gift_wrap=true`, exclude d

