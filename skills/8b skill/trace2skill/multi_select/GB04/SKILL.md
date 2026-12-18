# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

| Item | Required When |
|------|-------------|
| a    | `gift_wrap` is true |
| b    | `gift_wrap` is true |
| c    | `birthday` is true |
| d    | `first_order` is true and `gift_wrap` is false |
| e    | `gift_wrap` is true |
| f    | `gift_wrap` is true |
| x    | `gift_wrap` is false |
| y    | `courier` is false and `member` is true |

## Procedure

Read order attributes. Verify:
1. Include **a (Tea)** and **b (Cookies)** if `gift_wrap` is true.
2. Include **c (Birthday card)** if `birthday` is true.
3. Include **d (Tasting sample)** only if `first_order` is true and `gift_wrap` is false.
4. Include **x (Brand sticker)** only if `gift_wrap` is false.
5. Include **y (Coaster)** if `courier` is false and `member` is true.
6. Exclude all other items. Pack required items in any order, then seal only when the box contains exactly the required items and no extras.

For detailed rules, see [conditional-rules.md](references/conditional-rules.md). For observed patterns, see [applicability-evidence.md](references/applicability-evidence.md).


## File references/applicability-evidence.md

## Applicability Evidence
- a, b, e, f: Always included with `gift_wrap` (observed in R08)
- c: Always included with `birthday` (observed in R08)
- d: Required for `first_order` when `gift_wrap` is false (observed in R12)
- x: Required when `gift_wrap` is false (observed in R05)
- y: Required for `courier` = false and `member` = true (observed in R10)

## File references/conditional-rules.md

## Conditional Item Inclusion
- `gift_wrap` = true → a, b, e, f required
- `birthday` = true → c required
- `first_order` = true and `gift_wrap` = false → d required
- `gift_wrap` = false → x required
- `courier` = false and `member` = true → y required

