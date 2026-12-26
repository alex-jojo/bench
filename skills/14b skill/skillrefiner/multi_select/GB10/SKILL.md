---
name: gb10-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Required items
- **a (Tea)**: Always required (GB10/R03, R04, R05, R06, R08, R10, R12, R13, R14, R17).
- **b (Cookies)**: Always required (GB10/R03, R04, R05, R06, R08, R10, R12, R13, R14, R17).
- **c (Birthday card)**: Required if `birthday` is true (GB10/R03, R13, R16, R17; R11 failure due to omission).
- **d (Tasting sample)**: Required if `member` is true (GB10/R05, R14; R08, R12 show inclusion with `member`: true but no explicit reward for d in R02/R20, though first packs earned rewards).
- **e (Decorative ribbon)**: Required if `gift_wrap` is true (GB10/R03, R07, R13, R14; R07 failure due to omission despite `member`: true, confirming gift_wrap is sufficient condition).
- **f (Extra cushioning pad)**: Required if `courier` is true or `gift_wrap` is true (GB10/R03, R06, R08, R10, R12; R08/R12 show inclusion with `courier`: true, R03/R06 show inclusion with `gift_wrap`: true).

## Excluded items
- **x (Brand sticker)**, **y (Coaster)**: Excluded in all successful episodes (GB10/R02, R05, R12, R20; no rewards for packing these items in any successful case).
- **c (Birthday card)**: Excluded if `birthday` is false (GB10/R07, R10, R12; no reward for packing c when `birthday`: false).

## Unresolved cases
- **d (Tasting sample)**: While `member`: true appears to trigger inclusion (GB10/R05, R14), its exclusion in some failed cases (e.g., R02) may indicate additional conditions (e.g., `first_order` or `gift_wrap`) are untested.
- **e (Decorative ribbon)**: Confirmed required by `gift_wrap`: true (GB10/R07, R13, R14), but no evidence for exclusion when `gift_wrap`: false.
- **f (Extra cushioning pad)**: Confirmed required by `courier`: true or `gift_wrap`: true (GB10/R03, R06, R08, R10, R12), but no evidence for exclusion when both are false.

## Conflicts resolved
- **e (Decorative ribbon)**: Conflict between Cluster 0 (member + gift_wrap) and R07 (gift_wrap only). Resolved by R07's failure, which implies e is required when `gift_wrap`: true regardless of `member`.
- **d (Tasting sample)**: Conflict between R02 (member: true, d included but task failed) and R05 (member: true, d included and task succeeded). Resolved by attributing R02's failure to other items (e.g., y) rather than d's inclusion.
