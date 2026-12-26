# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

## Item inclusion rules

Use the following profile-specific rules:
- **Tea (a)** and **Cookies (b)** are always required as standard gift items.
- **Birthday card (c)** is required if `birthday: true` or `member: true`.
- **Tasting sample (d)** is required if `member: true`.
- **Decorative ribbon (e)** is required if `gift_wrap: true`.
- **Extra cushioning pad (f)** is required if `courier: true`.
- **Brand sticker (x)** is required if `member: true`.
- **Coaster (y)** is never required under any conditions.

## Procedure

1. Evaluate order attributes (birthday, courier, gift_wrap, member, first_order).
2. Apply inclusion rules:
   - Pack **Tea (a)** and **Cookies (b)** always.
   - Pack **Birthday card (c)** if `birthday: true` or `member: true`.
   - Pack **Tasting sample (d)** if `member: true`.
   - Pack **Decorative ribbon (e)** if `gift_wrap: true`.
   - Pack **Extra cushioning pad (f)** if `courier: true`.
   - Pack **Brand sticker (x)** if `member: true`.
3. Verify the box contains exactly one unit of every required item.
4. Seal only after final verification.

- See [applicability evidence](references/applicability-evidence.md) for condition details


## File references/applicability-evidence.md

# Applicability Evidence

**a (Tea), b (Cookies):** Always required
**c (Birthday card):** Required for `birthday` or `member`
**d (Tasting sample):** Required for `member`
**e (Decorative ribbon):** Required for `gift_wrap`
**f (Extra cushioning pad):** Required for `courier`
**x (Brand sticker):** Required for `member`
**y (Coaster):** Never required

