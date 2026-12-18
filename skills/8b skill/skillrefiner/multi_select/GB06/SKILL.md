---
name: gb06-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules

Use the instance's recorded evidence to determine required items.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

## Item Conditions

- **a (Tea)**: Required when `first_order` is true (R05, R06, R09).
- **b (Cookies)**: Required when `gift_wrap` or `first_order` is true (R02, R06, R09).
- **c (Birthday card)**: Required when `birthday` is true (R04, R07, R19, R20).
- **d (Tasting sample)**: Required when `gift_wrap` or `first_order` is true (R02, R06, R09).
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (R02, R06, R09, R13).
- **f (Extra cushioning pad)**: Required when `courier` is true (R06, R09, R12).
- **y (Coaster)**: Unresolved; no consistent rule (R17, R18).
- **x (Brand sticker)**: Unresolved; no clear condition (R03, R15).

## Packing Actions

Pack items based on the above conditions. Seal when the box contains exactly the required items and no others.

## Key Observations

- **R05**: Confirms `a`, `b`, `d` are required for `first_order` = true.
- **R06**: Validates `a`, `b`, `d`, `e`, `f` for `gift_wrap`/`first_order`/`courier` = true.
- **R07**: Confirms `c` is required for `birthday` = true.
- **R10**: Rules out `e` when `gift_wrap` = false.
- **R15**: `a`, `b` are rewarded with `member` = true, but no direct rule.
- **R18**: `y` included with `courier` = true but no reward, indicating uncertainty.

