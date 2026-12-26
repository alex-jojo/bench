# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

## Item inclusion rules

Apply these attribute-based rules:
- **a (Tea)**: Required when `first_order=true`.
- **b (Cookies)**: Required when `first_order=true`.
- **c (Birthday card)**: Required when `birthday=true`.
- **d (Tasting sample)**: Required when `first_order=true` OR `courier=true`.
- **e (Decorative ribbon)**: Required when `gift_wrap=true`.
- **f (Extra cushioning pad)**: Required when `courier=true`.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.
- **Verify all items against the current order's attributes before packing. See [Applicability Evidence](references/applicability-evidence.md) for detailed conditions.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.


1. Check order attributes: `birthday`, `first_order`, `courier`, `gift_wrap`.
2. Apply inclusion rules:
   - Always include a (Tea) and b (Cookies) if `first_order=true`.
   - Include c (Birthday card) if `birthday=true`.
   - Include d (Tasting sample) if `first_order=true` OR `courier=true`.
   - Include e (Decorative ribbon) if `gift_wrap=true`.
   - Include f (Extra cushioning pad) if `courier=true`.
   - Exclude x (Brand sticker) and y (Coaster) under all conditions.
3. Validate no extraneous items are packed.
4. Seal only when all required items are included exactly once.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Detailed conditions for item inclusion based on order attributes.
---
# Applicability Evidence for Gift Packing

## First-order customer pattern (R20)
When `first_order=true` (regardless of other attributes), the following items are required:
- Tea (a)
- Cookies (b)
- Tasting sample (d)

## Courier delivery indicator (R20)
When `courier=true`, Tasting sample (d) is added to the box. This applies even if `first_order=false`.

## Birthday card dependency (R11)
Birthday card (c) is required only when `birthday=true`.

## Gift wrap dependency (R11)
Decorative ribbon (e) is required when `gift_wrap=true`, regardless of other attributes.

## Exclusions
- Brand sticker (x) and Coaster (y) are never required based on all observed profiles.

