---
name: multi-select-gb01-r02
description: |
  Gift Packing Skill (Provisional) with core rules delegation
---

# Gift Packing Skill (Provisional)

## Purpose
Pack gift box with items based on order attributes, delegating core rules to shared packing logic.

## When to Use
Used for gift-packing workflows with:
- `birthday`, `first_order`, and `courier` attributes
- Shelf items a, b, c, f available

## Inputs / Expected Context
- Order slip with `birthday`, `first_order`, and `courier` attributes
- Access to shelf items a (Tea), b (Cookies), c (Birthday card), f (Extra cushioning pad)
- Delegation to [reuse skill: core-packing-rules | when: birthday, gift_wrap, courier attributes are present | provides: packs c, e, f as needed]

## Workflow
1. [reuse skill: core-packing-rules | when: birthday, gift_wrap, courier attributes are present | provides: packs c, e, f as needed]
2. Pack `b (Cookies)` and `a (Tea)` if `first_order: true`
3. Seal the box when all required items are included

## Verification
- Confirm presence of item c when `birthday: true`
- Confirm presence of items b and a when `first_order: true`
- Confirm presence of item f when `courier: true`
- Ensure no extra copies of any items are added

## Constraints / Guardrails
- Only handles items a, b, c, f
- `first_order` is the only attribute influencing a and b
- No evidence confirms/excludes influence of other attributes on a, b, or f
- Items d, e, x, y are not included here (exclusion not confirmed as a rule)

## Output
Exactly one unit each of required items c (when birthday), b/a (when first_order), and f (when courier) added to the gift box
