# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

### Item Inclusion Rules

- **a (Tea) and b (Cookies):** Required when `first_order` is true.
- **c (Birthday card):** Required when `birthday` is true.
- **d (Tasting sample):** Required when `gift_wrap` is true OR `member` is true and `birthday` is false.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **f (Extra cushioning pad):** Required when `courier` is true OR `gift_wrap` is true.
- **x (Brand sticker), y (Coaster):** Never required under any conditions.

## Procedure

1. Validate order attributes (`courier`, `birthday`, `member`, `gift_wrap`, `first_order`).
2. Apply inclusion rules:
   - Add **a** and **b** if `first_order` is true.
   - Add **c** if `birthday` is true.
   - Add **d** if `gift_wrap` is true OR `member` is true and `birthday` is false.
   - Add **e** if `gift_wrap` is true.
   - Add **f** if `courier` is true OR `gift_wrap` is true.
3. Verify all required items are present (exactly one unit each).
4. Seal the box only after all required items have been first packed and rewarded with 1-point steps.
5. Refer to [Applicability Evidence](references/applicability-evidence.md) for condition-specific rules.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Conditions for item inclusion based on order attributes
---
# Applicability Evidence for Gift Packing

## Instance R17: First-Time Customer Items
When `first_order: true`, Tea (a) and Cookies (b) are required. Both received 1-point rewards in R17 when packed.

## Instance R18: Gift Wrap and Courier Triggers
When `gift_wrap: true` or `courier: true`, Extra cushioning pad (f) is required. This was confirmed in R18 by including f in both scenarios.

## Instance R05: Gift Wrap Excludes Tasting Sample
When `gift_wrap: true`, Tasting sample (d) is excluded. Confirmed by failed seal in R05 where d was erroneously included.

## Sealing Requirement
Sealing succeeds only when all required items are packed exactly once. Episode R17's successful seal confirmed this rule.

