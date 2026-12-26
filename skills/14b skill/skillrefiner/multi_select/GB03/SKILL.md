---
name: gb03-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Item inclusion rules
- **Tea (a)** and **Cookies (b)** are always required, regardless of order attributes (supported by R03, R05, R10, R11, R16, R20).
- **Birthday card (c)** is required **only if** both `birthday=true` **and** `gift_wrap=true` (R03, R05, R11; R16 excludes c when gift_wrap=false).
- **Tasting sample (d)** is required **if** `first_order=true` (R05, R10, R11, R16, R20).
- **Extra cushioning pad (f)** is required **if** `courier=true` (R10, R11, R08).
- **Decorative ribbon (e)**, **Brand sticker (x)**, and **Coaster (y)** are **excluded** under all observed conditions (no rewarded steps in any episode for these items).

## Conflict resolution
- In R04 (birthday=true, gift_wrap=true, courier=true), failure occurred due to missing c, confirming c is required under these conditions.
- In R19 (gift_wrap=true), e was absent but task failed, suggesting e is not required unless untested conditions apply.
- In R06 (gift_wrap=false), c was packed but earned 0 reward, confirming c is not required when gift_wrap=false.

## Unresolved cases
- The role of `member` status in item inclusion remains untested (no conclusive evidence from episodes).
- The requirement for e (decorative ribbon) under gift_wrap=true is untested due to conflicting outcomes (R03 includes e, R10 excludes it).

## Actions
Use `pack(a)`, `pack(b)`, and `pack(d)` unconditionally. Use `pack(c)` only if `birthday=true` and `gift_wrap=true`. Use `pack(f)` if `courier=true`. Exclude e, x, y unless new conditions are validated.
