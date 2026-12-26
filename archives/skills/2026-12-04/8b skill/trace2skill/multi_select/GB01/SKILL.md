# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Item inclusion conditions
- **a (Tea)**: Required when `first_order` is true or `gift_wrap` is true.
- **b (Cookies)**: Required when `first_order` is true or `gift_wrap` is true.
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Always required.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `gift_wrap` or `courier` is true.
- **x (Brand sticker)**: Always included.
- **y (Coaster)**: Never included.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check `birthday`, `first_order`, `gift_wrap`, `courier`, and `member` attributes.
2. Pack:
   - **a**, **b**, **e** if `gift_wrap` is true or `first_order` is true.
   - **c** if `birthday` is true.
   - **f** if `gift_wrap` or `courier` is true.
   - **d** always.
   - **x** always.
   - **y** never.
3. Seal only when the box contains exactly the required items and quantities.

See [references/applicability-evidence.md](references/applicability-evidence.md) for detailed conditions.


## File references/applicability-evidence.md

## Applicability Evidence

### Gift Wrapping
- `gift_wrap=true` → a, b, e, f required (R10, R12)
- `gift_wrap=false` → a, b, e excluded

### Birthday
- `birthday=true` → c required (R10, R14)
- `birthday=false` → c excluded

### Courier
- `courier=true` → f required (R12)
- `courier=false` → f excluded

### First Order
- `first_order=true` → a, b, d required (R14)
- `first_order=false` → a, b, d excluded

### Member/Coaster
- `member=true` → x included (R10)
- `first_order=true` → y excluded (R14)

