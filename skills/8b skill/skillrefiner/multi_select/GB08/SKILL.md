---
name: gb08-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules

### Always required items
- **a (Tea)** and **b (Cookies)** are required in all observed cases, regardless of order attributes.
- **f (Extra cushioning pad)** is required when **courier** is true (GB08/R01, GB08/R02, GB08/R15, GB08/R20).

### Conditional requirements
- **c (Birthday card)** is required when **birthday** is true **and** **gift_wrap** is false (GB08/R06, GB08/R15, GB08/R03). If **gift_wrap** is true, c is excluded (GB08/R17, GB08/R18).
- **e (Decorative ribbon)** is required when **gift_wrap** is true (GB08/R06, GB08/R12, GB08/R17, GB08/R18). If **gift_wrap** is false, e is excluded (GB08/R04, GB08/R05).
- **d (Tasting sample)** is required when **member** is true **and** **first_order** is false (GB08/R19). Excluded otherwise (GB08/R10, GB08/R14).

### Excluded items
- **x (Brand sticker)** and **y (Coaster)** are excluded in all observed cases (GB08/R03, GB08/R05, GB08/R13, GB08/R19).

## Procedure
1. Pack **a** and **b** first as they are always required.
2. Add **f** if **courier** is true.
3. Include **c** only if **birthday** is true **and** **gift_wrap** is false.
4. Add **e** if **gift_wrap** is true.
5. Include **d** only if **member** is true **and** **first_order** is false.
6. Seal the box only after confirming all required items are included and no excluded items are present.

## Key observations
- **Conflict resolution**: c and e are mutually exclusive based on gift_wrap status (GB08/R17, GB08/R18).
- **Unresolved**: d's inclusion depends on member/first_order interaction, confirmed in GB08/R19 but untested in other cases.
- **Consistent**: a and b are always required (12/12 positive examples).
