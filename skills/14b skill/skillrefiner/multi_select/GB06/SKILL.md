---
name: gb06-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Item Inclusion Rules

### Required Items
- **a (Tea)**: Required if `first_order` is true, or if `member` is true and `first_order` is false (GB06/R07, GB06/R19).
- **b (Cookies)**: Required if `first_order` is true, or if `member` is true and `first_order` is false (GB06/R07, GB06/R19).
- **c (Birthday card)**: Required if `birthday` is true (GB06/R07, GB06/R19, GB06/R20). Excluded if `birthday` is false (GB06/R01, GB06/R05, GB06/R14).
- **d (Tasting sample)**: Required if `first_order` is true or `gift_wrap` is true (GB06/R01, GB06/R02, GB06/R06).
- **e (Decorative ribbon)**: Required if `gift_wrap` is true (GB06/R02, GB06/R07, GB06/R20).
- **f (Extra cushioning pad)**: Required if `courier` is true (GB06/R06, GB06/R07, GB06/R09).

### Excluded Items
- **x (Brand sticker)**, **y (Coaster)**: No evidence of inclusion in any successful task (GB06/R01, GB06/R02, GB06/R18).

### Unresolved Conflicts
- **a (Tea), b (Cookies)**: Inclusion in R18 (GB06/R18) when `member` is false and `first_order` is false conflicts with current rules. No clear resolution.
- **c (Birthday card)**: Excluded in R06 (GB06/R06) despite `birthday` being true; no definitive rule for this case.
- **e (Decorative ribbon)**: Packed in R03 (GB06/R03) when `gift_wrap` is false, but task failed. Unclear if this was a valid inclusion.
