---
name: gb11-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Rules
- **a (Tea)**: Required when `first_order` is true or `gift_wrap` is true.
- **b (Cookies)**: Required when `first_order` is true or `gift_wrap` is true.
- **c (Birthday card)**: Required when `birthday` is true and `gift_wrap` is false.
- **d (Tasting sample)**: Required when `first_order` is true or `gift_wrap` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `courier` is true.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Key Observations
- Trace R05: `first_order` and `courier` true → a, b, d, f included.
- Trace R08: `gift_wrap` true → e included; y not included.
- Trace R16: `gift_wrap` true → e included; c excluded despite `birthday` true.
- Trace R14: `first_order` and `gift_wrap` true → a, b, d included.
- Trace R04: `first_order` true → a, b, d included; c excluded.

## Conflicts Resolved
- `c` is excluded when `gift_wrap` is true, overriding `birthday` status.
- `y` is never required, despite `gift_wrap` being true in some cases.
