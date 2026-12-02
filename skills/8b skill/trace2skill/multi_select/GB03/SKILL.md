# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Conditional Requirements
- **c (Birthday card)**: Required only if `birthday` is true.
- **d (Tasting sample)**: Required independently of all attributes (confirmed in R07).
- **e (Decorative ribbon)**: Required only if `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required only if `courier` is false.
- **y (Coaster)**: Required only if `first_order` is true.

### Always Required
- **a (Tea)**: Always included.
- **b (Cookies)**: Always included.
- **x (Brand sticker)**: Always included.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check `birthday`, `gift_wrap`, `courier`, and `first_order` attributes.
2. Include:
   - `c` if `birthday` is true.
   - `e` if `gift_wrap` is true.
   - `f` if `courier` is false.
   - `y` if `first_order` is true.
3. Always include `a`, `b`, and `x`.
4. Cross-verify against [applicability-evidence](references/applicability-evidence.md) for complex cases.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Detailed conditions for item inclusion based on order attributes
---
# Item Applicability

## Birthday card (c)
- **Required if**: `birthday` is true.
- **Never required if**: `birthday` is false (confirmed in R07).

## Tasting sample (d)
- **Required if**: No explicit attribute dependency (packed in R07 with `gift_wrap` false).

## Decorative ribbon (e)
- **Required if**: `gift_wrap` is true.

## Extra cushioning pad (f)
- **Required if**: `courier` is false.

## Coaster (y)
- **Required if**: `first_order` is true.

## Always Required
- `a`, `b`, and `x` are mandatory regardless of attributes.

