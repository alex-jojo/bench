---
name: gb04-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Rules
- When `birthday` is true, pack `c` (Birthday card).
- When `gift_wrap` is true, pack `e` (Decorative ribbon).
- Always pack `a` (Tea) and `b` (Cookies).
- When `first_order` is true and `gift_wrap` is true, pack `d` (Tasting sample).
- When `courier` is true, pack `f` (Extra cushioning pad).
- Exclude `x` (Brand sticker) and `y` (Coaster) under tested conditions.

## Key Observations
- `c` is required when `birthday` is true (GB04/R05, R08, R18).
- `e` is required when `gift_wrap` is true (GB04/R08, R18, R19).
- `a` and `b` are always included (Cluster 2, R05, R15, R18).
- `d` is included when `first_order` and `gift_wrap` are true (R17, R15).
- `f` is included when `courier` is true (R04, R17).
- `x` and `y` are excluded in all tested cases (Cluster 2, R05, R15, R18).

## Conflicts and Resolutions
- `d` inclusion is ambiguous (R14, R17, R18), but resolved based on `first_order` and `gift_wrap` conditions.
- `f` is required when `courier` is true, despite conflicting observations (R18).
