---
name: gb12-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Policy
- **c (Birthday card)**: Required when `birthday` is true (R06, R17, R15).
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (R02, R18, R14).
- **a (Tea)**: Required when `member` is true (R05, R06, R08).
- **b (Cookies)**: Required when `member` is true (R05, R06, R08).
- **d (Tasting sample)**: Required when `gift_wrap` is false (R05, R08).
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true or `courier` is true (R06, R08).
- **x (Brand sticker)** and **y (Coaster)**: Excluded when `member` is true (R19).

## Key Observations
- **R14**: Conflicting case where `c` was excluded despite `birthday` and `gift_wrap` being true, suggesting additional conditions (e.g., `courier` status) may influence inclusion.
- **R17**: `c` included when `birthday` and `gift_wrap` are true, aligning with the primary rule.
- **R15**: `c` included when `birthday` is true and `gift_wrap` is true, with `courier` false.

