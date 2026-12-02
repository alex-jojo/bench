# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Core gift wrapping items
- **Decorative ribbon (e)**: Required when `gift_wrap` is true.
- **Extra cushioning pad (f)**: Required when `courier` is true.
- **Tasting sample (d)**: Required when `birthday` is true.

### Birthday occasion items
- **Birthday card (c)**: Required when `birthday` is true and `gift_wrap` is true.

### Member benefits
- **Tea (a)**: Required when `member` is true and `gift_wrap` is true.
- **Cookies (b)**: Required when `gift_wrap` is true or `first_order` is true.

### Additional items
- **Brand sticker (x)**: Required when `member` is true.
- **Coaster (y)**: Required when `first_order` is true.

### Verification step
Always verify `birthday`, `member`, `first_order`, `courier`, and `gift_wrap` attributes before packing.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Evaluate order attributes: `birthday`, `member`, `first_order`, `courier`, and `gift_wrap`.
2. Pack items based on the inclusion rules above, ensuring no extras.
3. Seal the box only when it contains exactly the required items.

- [applicability-evidence](references/applicability-evidence.md)


## File references/applicability-evidence.md

### Applicability Evidence
- `member` true → include a, b, x.
- `birthday` true → include c, d.
- `gift_wrap` true → include e.
- `courier` true → include f.
- `first_order` true → include y.
- `gift_wrap` false → exclude b (if member).

