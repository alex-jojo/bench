---
name: gb07-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules

Use the instance's recorded evidence to determine item inclusion based on order attributes.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

## Item conditions

### Required items
- **f (Extra cushioning pad)**: Required if `courier` is true. Confirmed in GB07/R01, GB07/R03, GB07/R11, GB07/R18.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true. Confirmed in GB07/R02, GB07/R07, GB07/R13, GB07/R17, GB07/R20.
- **c (Birthday card)**: Required if `birthday` is true. Confirmed in GB07/R02, GB07/R15, GB07/R18. Note: Excluded in GB07/R07 when `gift_wrap` is false, suggesting possible dependency on additional attributes.
- **a (Tea)**: Required if `gift_wrap` or `first_order` is true. Confirmed in GB07/R02, GB07/R10, GB07/R15, GB07/R19. Unresolved in GB07/R07 when `gift_wrap` is true but no clear trigger.
- **b (Cookies)**: Required if `first_order` is true. Confirmed in GB07/R03, GB07/R10, GB07/R15, GB07/R19. Unresolved in GB07/R07 when `gift_wrap` is true.
- **y (Coaster)**: Required only if `gift_wrap` is true. Confirmed in GB07/R08, GB07/R14, GB07/R19.

### Excluded items
- **d (Tasting sample)**: Not required for any tested attribute combination. Excluded in GB07/R05, GB07/R09, GB07/R10, GB07/R19.
- **x (Brand sticker)**: No confirmed conditions. Excluded in GB07/R07, GB07/R12, GB07/R16.

### Untested items
- **d (Tasting sample)**: No clear attribute linkage. Included in GB07/R01, GB07/R04, GB07/R09 but not rewarded.
- **x (Brand sticker)**: Possible dependency on `member` or `courier` attributes (unconfirmed).

## Packing policy

1. Pack `f` if `courier` is true.
2. Pack `e` if `gift_wrap` is true.
3. Pack `c` if `birthday` is true and `gift_wrap` is true (confirmed in GB07/R15, GB07/R18). If `gift_wrap` is false, exclusion is possible (GB07/R07).
4. Pack `a` if `gift_wrap` or `first_order` is true.
5. Pack `b` if `first_order` is true.
6. Pack `y` if `gift_wrap` is true.
7. Exclude `d` and `x` unless additional attributes trigger them (unresolved).

## Sealing

Call `seal()` only when the box contains exactly the required items and no extras. Verify all rewarded items match the final box.

