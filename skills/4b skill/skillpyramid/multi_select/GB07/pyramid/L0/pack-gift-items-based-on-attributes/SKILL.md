---
name: pack-gift-items-based-on-attributes
description: |
  Pack required gift items according to order attributes (member, courier, gift_wrap, birthday) using a fixed attribute-driven policy.
---

# Pack Gift Items Based on Order Attributes

## Purpose
Packs required items for a gift box according to order attributes: member, courier, gift_wrap, birthday. Ensures exactly one unit of each required item based on attribute evaluations.

## When to Use
- When determining required items for a gift box based on order attributes.
- When packing a gift box for a birthday, courier delivery, gift wrapping, or member status.

## Inputs / Expected Context
- `member` (boolean)
- `courier` (boolean)
- `gift_wrap` (boolean)
- `birthday` (boolean)

## Workflow
1. [reuse skill: pack-items-based-on-attributes | when: member is true | provides: a, b]
2. [reuse skill: pack-items-based-on-attributes | when: courier is true | provides: d, f]
3. [reuse skill: pack-items-based-on-attributes | when: gift_wrap is true | provides: e, y]
4. [reuse skill: pack-items-based-on-attributes | when: birthday is true | provides: c]
5. [reuse skill: pack-items-based-on-attributes | when: member and courier are true | provides: x]

## Verification
- Box contains exactly one unit of each required item (a, b, d, f, e, y, c, x) based on attribute evaluations.
- No extra items are included beyond those required by the attributes.
- Missing required items or extra items invalidate the sealed box.

## Constraints / Guardrails
- Attributes are evaluated in order of precedence: member > courier > gift_wrap > birthday.
- Items are packed only when their respective conditions are met.
- No item is removed after packing.
- Sealing is only allowed when the box contains exactly one unit of each required item.

## Output
Box with exactly one unit of each required item (a, b, d, f, e, y, c, x) based on attribute evaluations.
