---
name: gb03-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence to determine item inclusion conditions.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Item inclusion conditions

### Required items
- **a (Tea)**: Required when `first_order` is true or `member` is true. (Supported by R16, R18, R20)
- **b (Cookies)**: Required when `first_order` is true or `member` is true. (Supported by R16, R18, R20)
- **c (Birthday card)**: Required only when `birthday` and `gift_wrap` are both true. (Supported by R03, R12, R17)
- **d (Tasting sample)**: Required when `first_order` is true (regardless of `gift_wrap`). (Supported by R10, R16, R18)
- **e (Decorative ribbon)**: Required when `gift_wrap` is true. (Supported by R03, R05, R08, R12)
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true. (Supported by R08, R10, R12)

### Excluded items
- **c (Birthday card)**: Excluded when `gift_wrap` is false (observed in R06, R17). 
- **e (Ribbon), f (Cushioning), x (Sticker), y (Coaster)**: No confirmed exclusion rules; conditions remain untested.

### Untested items
- **x (Brand sticker)**: No clear inclusion/exclusion pattern in observed cases.
- **y (Coaster)**: No clear inclusion/exclusion pattern in observed cases.

## Conflict resolution
- **c (Birthday card)**: Conflicts between `birthday`-only and `gift_wrap`-dependent conditions resolved by R06 and R17, confirming `birthday` and `gift_wrap` both required.
- **a/b (Tea/Cookies)**: Conflicts between `first_order`/`member` conditions resolved by R16, R18, R20, confirming both attributes trigger inclusion.
- **d (Tasting sample)**: Conflicts between `gift_wrap`-dependent and `first_order`-only conditions resolved by R16, confirming `first_order` is sufficient.

## Actions
1. Use `pack(item)` for required items based on current order attributes.
2. Call `seal()` only when the box contains exactly the required items and no extras.

