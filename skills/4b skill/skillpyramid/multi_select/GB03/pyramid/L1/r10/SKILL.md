---
name: multi-select-gb03-r10
description: |
  Gift Box Packing for Profile-28 with birthday card integration
---

# Gift Box Packing for Profile-28

## Purpose
Packs a gift box based on order attributes, including conditional inclusion of birthday card when applicable.

## When to Use
- When packing a gift box for an order with specified attributes
- When the birthday attribute is true and no conflicting packing rules apply

## Inputs / Expected Context
- `birthday`: Boolean value indicating if the order is for a birthday
- `gift_wrap`: Boolean value (optional, but relevant for other conditions)
- `member`: Boolean value (optional, but relevant for other conditions)
- `first_order`: Boolean value (optional, but relevant for other conditions)
- `courier`: Boolean value (optional, but relevant for other conditions)

## Workflow
1. Pack items based on the following:
   - `gift_wrap` = true → include `a`, `b`, `d`, `f`
   - `courier` = true → include `d`, `f`
   - `first_order` = true → include `b`
2. [reuse skill: pack-birthday-card-on-birthday | when: birthday is true | provides: pack c (Birthday card)]
3. Seal the box only after including exactly one unit of each required item

## Verification
- Confirm the box contains exactly one unit of each required item
- Ensure birthday card is included only when `birthday` is true
- Verify no conflicting items are added when packing rules override each other

## Constraints / Guardrails
- Only applies when `birthday` is true and no conflicting packing rules override it
- Does not interfere with other packing rules (e.g., gift_wrap, member, first_order)
- Assumes no conflicting conditions override this rule

## Output
A box containing:
- `a` (Tea) when `gift_wrap` is true
- `b` (Cookies) when `gift_wrap` and `first_order` are true
- `d` (Tasting sample) when `courier` is true
- `f` (Extra cushioning pad) when `courier` is true
- `c` (Birthday card) when `birthday` is true
- No other items unless required by attribute conditions
