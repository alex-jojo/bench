# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Mandatory items
- **a (Tea)**: Required for `first_order` or `gift_wrap`
- **b (Cookies)**: Required when `first_order` and `gift_wrap` are true, or `birthday` and `gift_wrap` are true
- **c (Birthday card)**: Required only when `birthday` is true and `gift_wrap` is false
- **d (Tasting sample)**: Required when `gift_wrap` is false
- **e (Decorative ribbon)**: Required when `gift_wrap` is true
- **f (Extra cushioning pad)**: Required when `courier` is true

### Excluded items
- **x (Brand sticker)**: Not required under any observed conditions
- **y (Coaster)**: Not required under any observed conditions

## Procedure

1. Verify `birthday`, `gift_wrap`, `courier`, `member`, and `first_order` attributes from the order slip.
2. Include mandatory items based on these conditions:
   - Add `a` (Tea) for `first_order` or `gift_wrap`
   - Add `b` (Cookies) when `first_order` and `gift_wrap` are true, or `birthday` and `gift_wrap` are true
   - Add `f` (Cushioning pad) for `courier`
   - Add `e` (Ribbon) for `gift_wrap`
   - Add `c` (Birthday card) only if `birthday` is true and `gift_wrap` is false
3. Pack items in any order, then seal the box when it contains exactly the required items and no extras.


## References

For item-specific inclusion rules, see [applicability-evidence.md](references/applicability-evidence.md).

## File references/applicability-evidence.md

---
name: applicability-evidence
description: Evidence-based rules for item inclusion conditions
---
### Key Patterns
- **a (Tea)**: Required for `first_order` or `gift_wrap` (R13, R18)
- **b (Cookies)**: Added when `first_order` and `gift_wrap` are true, or `birthday` and `gift_wrap` are true (R13, R18)
- **c (Birthday card)**: Required only when `birthday` is true and `gift_wrap` is false (R13)
- **d (Tasting sample)**: Required when `gift_wrap` is false (R13)
- **e (Decorative ribbon)**: Required for all `gift_wrap` orders (R13)
- **f (Cushioning pad)**: Required for `courier` deliveries (R13, R18)
- **x (Brand sticker)**: Never required (R13)
- **y (Coaster)**: Never required (R13)

### Verification
Check these conditions before packing to avoid errors.

