---
name: gb05-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Required Items
- **a (Tea)**: Always required.
- **b (Cookies)**: Always required.
- **c (Birthday card)**: Required if `birthday` is true.
- **d (Tasting sample)**: Required if `first_order` is true.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required if `courier` is true.

## Excluded Items
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Unresolved Cases
- **d (Tasting sample)**: Confirmed required for `first_order=true` (R08, R13, R20), but no evidence for exclusion when `first_order=false`.
- **e (Decorative ribbon)**: Confirmed required for `gift_wrap=true` (R06, R08, R11, R13), but R12 shows inclusion when `gift_wrap=false` without failure, suggesting it may be optional in some cases.
- **f (Extra cushioning pad)**: Confirmed required for `courier=true` (R06, R08, R16, R18), but R10 shows exclusion when `courier=true` leading to failure, indicating it is mandatory.

## Key Observations
- **R02, R04, R06, R11, R12**: Items a and b are always included in successful boxes.
- **R05, R10**: Item c is only rewarded when `birthday=true`.
- **R06, R08, R11, R13**: Item e is rewarded when `gift_wrap=true`.
- **R06, R08, R16, R18**: Item f is rewarded when `courier=true`.
- **R08, R13, R20**: Item d is rewarded when `first_order=true`.
- **R01, R14, R15**: Items x and y are packed without reward, confirming exclusion.
