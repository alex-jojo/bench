---
name: gb08-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Item inclusion rules
- **a (Tea)**: Required unconditionally in all cases where it appears in successful boxes (R01, R02, R04, R19, R20). No exceptions observed.
- **b (Cookies)**: Required unconditionally in all cases where it appears in successful boxes (R01, R02, R04, R19, R20). No exceptions observed.
- **c (Birthday card)**: Required when **birthday** is true (R06, R15, R16). Exception: R18 shows a successful task without c when **gift_wrap** is true, but this may indicate a conditional override (unresolved).
- **d (Tasting sample)**: Required when **member** is true (R04, R19). No exceptions observed.
- **e (Decorative ribbon)**: Required when **gift_wrap** is true (R06, R12, R17). Excluded when **gift_wrap** is false (R15).
- **f (Extra cushioning pad)**: Required when **courier** is true (R01, R02, R13, R14, R20). No exceptions observed.
- **x (Brand sticker), y (Coaster)**: Excluded in all observed cases unless explicitly required by untested conditions (R03, R05, R07, R14).

## Key observations
- **R16** confirms **c** is required when **birthday** is true, but **R18** shows an untested exception where **c** was excluded despite **birthday** being true.
- **R03, R05, R07, R14** confirm **x**, **y**, and **d** are not required under tested conditions (e.g., **first_order** or **member** true, **courier** false).
- **R06, R12, R17** confirm **e** is required when **gift_wrap** is true, and **R15** shows exclusion when **gift_wrap** is false.
- **R01, R02, R13, R14, R20** confirm **f** is required when **courier** is true.
