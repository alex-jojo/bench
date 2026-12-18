---
name: gb05-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

# Rules
- **Item c (Birthday card)** is required if `birthday` is true. Excluded if `birthday` is false.
- **Item d (Tasting sample)** is required if `first_order` is true.
- **Item e (Decorative ribbon)** is required if `gift_wrap` is true. When `birthday` is true, e is included regardless of `gift_wrap`.
- **Item f (Extra cushioning pad)** is required if `courier` is true.
- **Item a (Tea)** is required if `first_order` is true and either `member` or `courier` is true. Always included in successful boxes when `first_order` is true.
- **Item b (Cookies)** is required if `first_order` is true. Also included when `courier` is true.
- **Items x (Brand sticker)** and **y (Coaster)** are untested and excluded by default.

# Conditions
- `birthday` = true → pack c
- `first_order` = true → pack d, b, a
- `gift_wrap` = true → pack e
- `courier` = true → pack f
- `member` = true → pack a (if `first_order` is true)

# Exceptions
- `birthday` = false → exclude c
- `gift_wrap` = false → exclude e (unless `birthday` is true)
- `courier` = false → exclude f
- `first_order` = false → exclude d, b (unless `courier` is true)

# Unresolved
- `member` = true may influence a, but no direct rule confirmed.
- `gift_wrap` = false may include e if `birthday` is true (GB05/R07).
