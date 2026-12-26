---
name: gb11-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Required Items
- **a (Tea)** and **b (Cookies)** are always required, regardless of attributes.
- **d (Tasting sample)** is required if `first_order=true`.
- **e (Decorative ribbon)** is required if `gift_wrap=true`.
- **f (Extra cushioning pad)** is required if `courier=true` and `gift_wrap=false`.
- **c (Birthday card)** is required if `birthday=true` (supported by R10, R11, R15), but excluded in R16 (task success with `birthday=true`, `gift_wrap=true`, `courier=false`). This conflict remains unresolved.

## Excluded Items
- **x (Brand sticker)** is excluded if `gift_wrap=true` (R19, R09).
- **y (Coaster)** is excluded if `gift_wrap=true` (R19, R03).

## Untested Cases
- **c (Birthday card)** may have exceptions when `courier=false` despite `birthday=true` (R16).
- **a (Tea)** and **b (Cookies)** are always included, but their necessity under all conditions is untested in negative episodes (e.g., R05, R12).
- **d (Tasting sample)** may be excluded if `birthday=true` (R16), but this is untested.
- **f (Extra cushioning pad)** may be excluded if `courier=true` and `gift_wrap=true` (R14), but this is untested.

## Key Observations
- R10, R11, R15: `birthday=true` → include **c** (Birthday card) with reward=1.
- R16: `birthday=true`, `gift_wrap=true` → exclude **c** (task success).
- R05, R12: `first_order=true` → include **d** (Tasting sample) with reward=1.
- R13, R05: `courier=true`, `gift_wrap=false` → include **f** (Extra cushioning pad) with reward=1.
- R14: `courier=true`, `gift_wrap=true` → exclude **f** (task success).
- R19, R09: `gift_wrap=true` → exclude **x** (Brand sticker) and **y** (Coaster) with reward=0.
