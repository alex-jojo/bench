---
name: gb01-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules

Use the instance's recorded evidence to determine item inclusion.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

## Rules

- **Item 'a' (Tea)** is required when `member` is true **or** `first_order` is true.
- **Item 'b' (Cookies)** is required when `member` is true **or** `first_order` is true.
- **Item 'c' (Birthday card)** is required **only when** `birthday` is true.
- **Item 'd' (Tasting sample)** is required **only when** `first_order` is true.
- **Item 'e' (Decorative ribbon)** is required **only when** `gift_wrap` is true.
- **Item 'f' (Extra cushioning pad)** is required **when** `courier` is true **or** `gift_wrap` is true.
- **Items 'x' (Brand sticker)** and **'y' (Coaster)** are **never required** under any conditions.

## Key Observations

- **R01**: `member=true`, `first_order=false`, `courier=true` → 'a', 'b', 'f' included (confirmed for member/first_order linkage).
- **R02**: `birthday=true`, `first_order=true`, `courier=true` → 'c', 'a', 'b', 'f' included (confirmed for birthday/first_order linkage).
- **R05**: `gift_wrap=true`, `birthday=true` → 'e', 'f', 'c' included (confirmed for gift_wrap linkage).
- **R10**: `gift_wrap=true`, `birthday=true`, `courier=true` → 'e', 'f', 'c', 'a', 'b' included (confirmed for gift_wrap/courier linkage).
- **R12**: `birthday=true`, `gift_wrap=false` → 'c', 'e', 'a', 'b' included (confirmed for birthday linkage).
- **R15**: `courier=true` → 'f' included (confirmed for courier linkage).
- **R11**: `gift_wrap=false` → 'x' excluded (confirmed exclusion for gift_wrap=false).

## Conflicts Resolved

- **R01** and **R02** resolve conflicting data on 'a'/'b' inclusion: they are required when `member` or `first_order` is true.
- **R15** confirms 'a' is not required under `courier=true` alone, aligning with `member`/`first_order` conditions.
- **R11** and **R13** confirm 'x'/'y' are never required under any conditions.

