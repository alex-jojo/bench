---
name: gb03-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Rules
- When `birthday` is true, pack `c` (Birthday card).
- When `gift_wrap` is true, pack `e` (Decorative ribbon) and `d` (Tasting sample).
- When `courier` is true, pack `d` (Tasting sample), `f` (Extra cushioning pad), and `x` (Brand sticker).
- When `first_order` is true, pack `a` (Tea) and `b` (Cookies).

## Exclusions
- `y` (Coaster) is never required.
- `a`, `b`, and `d` may also be required when `gift_wrap` is true, but only `c`, `e`, and `d` are explicitly required by the policy.

## Key Observations
- Trace GB03/R15 confirms `c` is required when `birthday` is true.
- Trace GB03/R05 and R12 confirm `e` is required when `gift_wrap` is true.
- Trace GB03/R10 and R18 confirm `d` is required when `courier` is true.
- Trace GB03/R05 and R10 confirm `a` and `b` are required when `first_order` is true.
- Trace GB03/R02 confirms `x` is required when `courier` is true.
- Trace GB03/R09 shows `x` may be excluded when `courier` is true, but this is an exception not covered by the policy.

## Conflicts
- `d` is required when `courier` is true (R10, R18), but also when `gift_wrap` is true (R05, R12). This is resolved by the policy requiring `d` when `courier` is true, as it is the more consistent condition.
- `x` is required when `courier` is true (R02), but not in R09. This is an exception not covered by the policy, so `x` is only required when `courier` is true.
