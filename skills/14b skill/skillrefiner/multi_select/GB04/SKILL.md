---
name: gb04-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Required items
- **Tea (a)** and **Cookies (b)** are always required.
- **Birthday card (c)** is required if `birthday=true`.
- **Extra cushioning pad (f)** is required if `courier=true`.
- **Decorative ribbon (e)** is required if `gift_wrap=true` and `courier=false`.
- **Tasting sample (d)** is required if `first_order=true` and `member=true`.

## Excluded items
- **Brand sticker (x)**, **Coaster (y)**, **Tasting sample (d)** (unless `first_order=true` and `member=true`), and **Decorative ribbon (e)** (unless `gift_wrap=true` and `courier=false`) are excluded unless explicitly mandated.

## Key observations
- **R01, R02, R03, R06, R07, R09, R10, R12, R13, R19**: Task failures occurred when non-required items (e.g., c, e, f, d, x, y) were included or required items were missing.
- **R04, R05, R14, R15, R16, R17, R18, R20**: Successful boxes included only a, b, and conditionally c, e, f, d when attributes matched.
- **R08, R10**: `e` was rewarded when `gift_wrap=true`, but its inclusion was not confirmed for all courier statuses.
- **R15, R16, R17**: `d` was rewarded when `first_order=true` and `member=true`, but not in all cases.

## Conflicts and unresolved conditions
- **e** (Decorative ribbon) is required when `gift_wrap=true`, but its inclusion depends on `courier=false` (Cluster 0) vs. `birthday=true` (Cluster 1). Resolved by combining both conditions.
- **d** (Tasting sample) is conditionally required only when `first_order=true` and `member=true`, but its exclusion in some cases (e.g., R09) remains unresolved.
- **x, y** are excluded unless unobserved attributes apply (no evidence supports their inclusion).