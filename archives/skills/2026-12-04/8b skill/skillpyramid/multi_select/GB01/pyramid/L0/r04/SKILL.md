---
name: multi-select-gb01-r04
description: |
  Gift Packing Skill for Profile-11
---

```markdown
# Gift Packing Skill for Profile-11

## Applicability Rules
- **c (Birthday card)**: Required when `birthday` is true (confirmed by R04's failed attempt missing this item).
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (R04's box lacked this item, leading to task failure).
- **x (Brand sticker)**: Required when `gift_wrap` and `member` are both true (R04's attributes match, but this item was omitted).
- **a (Tea)**, **b (Cookies)**, **d (Tasting sample)**, **f (Extra cushioning pad)**, **y (Coaster)**: No confirmed rules; may be optional or context-dependent.

## Packing & Sealing Procedure
1. Pack **c** if `birthday` is true.
2. Pack **e** if `gift_wrap` is true.
3. Pack **x** if `gift_wrap` and `member` are both true.
4. Seal only after confirming all required items are included and no extras are present.

## Unresolved Uncertainty
- The role of `first_order` and `courier` in item selection remains untested.  
- Whether **a**, **b**, **d**, **f**, or **y** are required under other attribute combinations (e.g., `first_order` true) is not established.  
- R04's failure could stem from missing **e**/**x** or including **a**/**b** (unneeded items), but no direct evidence distinguishes these possibilities.
```
