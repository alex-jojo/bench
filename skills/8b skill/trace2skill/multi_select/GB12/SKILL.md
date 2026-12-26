---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Key Rules
- **a (Tea)**: Required when `gift_wrap` is true **and** `member` is true, or when `member` is true **and** `gift_wrap` is false.
- **b (Cookies)**: Required when `gift_wrap` is true **and** `member` is true, or when `member` is true **and** `gift_wrap` is false.
- **c (Birthday card)**: Required when `birthday` is true. Excluded if `gift_wrap` is true.
- **d (Tasting sample)**: Required if `gift_wrap` is true **or** `member` is true.
- **e (Decorative ribbon)**: Required **if and only if** `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required if `gift_wrap` is true **or** `courier` is true.
- **x (Brand sticker)**: Required if `gift_wrap` is true.
- **y (Coaster)**: Required if `gift_wrap` is true **but** excluded if both `gift_wrap` and `birthday` are true.

### Conditional Logic
Check `gift_wrap` first for e, x, y, and f. Verify `birthday` before adding c. Prioritize `member` and `first_order` for a and b. Always include d if `member` is true.

## Procedure

1. **Check order attributes**: Evaluate `birthday`, `gift_wrap`, `member`, `first_order`, and `courier`.
2. **Select required items**:
   - If `birthday` is true and `gift_wrap` is false, include c (Birthday card).
   - If `gift_wrap` is true, include e (Decorative ribbon), x (Brand sticker), and f (Cushioning pad). Add d (Tasting sample) if `member` is true.
   - If `member` is true and `gift_wrap` is false, include a (Tea) and b (Cookies).
   - If `first_order` is true and `gift_wrap` is true, include a (Tea).
   - Exclude c (Birthday card) if `gift_wrap` is true.
   - Other items (y, x, f) follow gift_wrap-specific rules.
3. **Pack the selected items** using `pack(item)` for each required item.
4. **Seal the box** with `seal()` only when all required items are included and no extras exist.
