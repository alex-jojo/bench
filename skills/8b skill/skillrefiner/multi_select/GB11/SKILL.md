---
name: gb11-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules

### Required items
- **a (Tea)** and **b (Cookies)** are always included. 
- **d (Tasting sample)** is required when `first_order` is true. 
- **e (Decorative ribbon)** is required when `gift_wrap` is true. 
- **c (Birthday card)** is required when `birthday` is true. 
- **f (Extra cushioning pad)** is required when `courier` is true. 

### Excluded items
- **y (Coaster)** is excluded when `gift_wrap` is true. 
- **x (Brand sticker)** and **y (Coaster)** are not required under any observed conditions. 

## Procedure

Use the following conditions to determine item inclusion:
1. Always include **a** and **b**.
2. Include **d** if `first_order` is true.
3. Include **e** if `gift_wrap` is true.
4. Include **c** if `birthday` is true.
5. Include **f** if `courier` is true.
6. Exclude **y** when `gift_wrap` is true.

Avoid including **x** and **y** unless explicitly required by untested conditions. 

## Key observations
- **a** and **b** are always included (R07, R14, R15, R20).
- **d** is required for `first_order` (R05, R12, R14).
- **e** is required for `gift_wrap` (R03, R08, R11, R15).
- **c** is required for `birthday` (R03, R10, R11, R15).
- **f** is required for `courier` (R05, R07, R12, R13).
- **y** is excluded when `gift_wrap` is true (R09, R19).

Conflicts resolved by prioritizing majority evidence over isolated exceptions (e.g., `c` included when `birthday` is false in R04 is considered an error).