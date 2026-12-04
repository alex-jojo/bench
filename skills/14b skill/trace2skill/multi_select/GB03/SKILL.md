# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

[Detailed Inclusion Rules](references/applicability-evidence.md): Specific conditions for each shelf item based on order attributes.

## Item inclusion rules

- **Birthday card (c)**: Required if `birthday` is true.
- **Decorative ribbon (e)**: Required if `gift_wrap` is true.
- **Extra cushioning pad (f)**: Required if `courier` is true.
- **Tasting sample (d)**: Required if `first_order` is true.
- **Tea (a)**: Required if `first_order` is true or `member` is true.
- **Cookies (b)**: Always required, regardless of attributes.
- **Brand sticker (x)**: Required if `member` is true.
- **Coaster (y)**: Never required unless explicitly stated.

See [Detailed Inclusion Rules](references/applicability-evidence.md) for additional conditions.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

## Applying Inclusion Rules
1. Check order attributes (birthday, gift_wrap, member, first_order, courier).
2. Apply rules:
   - Include **c** if `birthday`: true
   - Include **e** if `gift_wrap`: true
   - Include **f** if `courier`: true
   - Include **d** if `first_order`: true
   - Include **a** if `first_order`: true or `member`: true
   - Always include **b**
   - Include **x** if `member`: true
3. Pack required items only to maximize rewards.
4. Seal the box immediately after all required items are packed.
5. Verify the box contains exactly one unit of every required item.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Detailed conditions for item inclusion based on order attributes
---
# Item Inclusion Applicability Rules

## Success Case R11
- **d (Tasting sample), a (Tea), b (Cookies)**: Required when `first_order`: true (regardless of other attributes)
- **c (Birthday card)**: Required when `birthday`: true (Episode R11 reward: 1)
- **e (Decorative ribbon)**: Required when `gift_wrap`: true (Episode R11 reward: 1)
- **f (Extra cushioning pad)**: Required when `courier`: true (Patch 4 reference)
- **x (Brand sticker)**: Required when `member`: true (Patch 1/3 evidence)
- **b (Cookies)**: Always required (Patch 1 prioritized over conflicting rules)

