---
name: gb09-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

## Item inclusion rules

- **c (Birthday card)** is required when `birthday` is true (confirmed in R03, R06, R10, R13, R14, R15, R19, R20).
- **e (Decorative ribbon)** is required when `gift_wrap` is true (confirmed in R03, R08, R10, R14, R15, R17, R20).
- **f (Extra cushioning pad)** is required when `courier` is true (confirmed in R01, R03, R15, R17).
- **d (Tasting sample)** is required when `first_order` is true (confirmed in R02, R13, R14, R19, R20).
- **a (Tea) and b (Cookies)** are required when `member` is true or `first_order` is true (confirmed in R02, R13, R14, R18).

## Exclusions

- **x (Brand sticker)** and **y (Coaster)** are not required under any tested conditions (unresolved).

## Key observations

- `c` is required for `birthday=true` (R03, R06, R10, R13, R14, R15, R19, R20).
- `e` is required for `gift_wrap=true` (R03, R08, R10, R14, R15, R17, R20).
- `f` is required for `courier=true` (R01, R03, R15, R17).
- `d` is required for `first_order=true` (R02, R13, R14, R19, R20).
- `a` and `b` are required for `member=true` or `first_order=true` (R02, R13, R14, R18).

