---
name: gb09-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Policy

### Required items
- **a (Tea)**: Required when `first_order` is true.
- **b (Cookies)**: Required when `first_order` is true.
- **c (Birthday card)**: Required when `birthday` is true and `gift_wrap` is true.
- **e (Ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `courier` is true.

### Excluded items
- **d (Tasting sample)**: Unresolved; inclusion depends on conflicting conditions (see key_observations).
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

### Notes
- `d` is included in R02 (first_order: true, courier: true) but excluded in R18 (first_order: true, courier: true, gift_wrap: false), indicating dependency on both `courier` and `gift_wrap` attributes.
- `e` is required for `gift_wrap` true, as confirmed in R08, R10, and R18.
- `c` is required for `birthday` true and `gift_wrap` true, as seen in R03 and R18.

## Key Observations
- **R02**: `d` included when `first_order` true and `courier` true, conflicting with R18.
- **R18**: `c` excluded despite `birthday` true when `gift_wrap` false, confirming `c` requires `gift_wrap` true.
- **R11**: `y` included but not required, indicating `y` is never required.
- **R12**: `x` included when `member` true but not required, suggesting `x` is never required.

## Tool Calls
- `pack(a)` when `first_order` is true.
- `pack(b)` when `first_order` is true.
- `pack(c)` when `birthday` is true and `gift_wrap` is true.
- `pack(e)` when `gift_wrap` is true.
- `pack(f)` when `courier` is true.

## Completion
Call `seal()` when the box contains exactly one unit of every required item and no other items.
