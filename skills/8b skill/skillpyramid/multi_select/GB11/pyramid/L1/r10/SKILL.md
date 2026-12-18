---
name: multi-select-gb11-r10
description: |
  Gift Box Packing Policy with Conditional Item Inclusion for Gift Wrap
---

# Gift Box Packing Policy (Provisional)

## Purpose
Apply conditional item inclusion rules to pack a gift box based on order attributes, ensuring items are added only when specified conditions are met.

## When to Use
- When packing a gift box with conditional requirements for items like birthday cards and decorative ribbons.
- When gift wrapping is requested (`gift_wrap: true`), include associated items.

## Inputs / Expected Context
- Order attributes: `birthday` (bool), `gift_wrap` (bool), `member` (bool), `first_order` (bool), `courier` (bool)
- Shelf items: `c` (Birthday card), `e` (Decorative ribbon), `a` (Tea), `b` (Cookies), `d` (Tasting sample)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: birthday is true | provides: pack item c]
2. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack item e]
3. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack item a]
4. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack item b]
5. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack item d]
6. Seal when the box contains exactly the required items (no extras).

## Verification
- Confirm items `c` and `e` are included when `birthday` and `gift_wrap` are true, respectively.
- Ensure items `a`, `b`, and `d` are only added when `gift_wrap` is true.
- Validate no extra items are packed beyond the required conditions.

## Constraints / Guardrails
- Only applies to items explicitly defined in the skill's applicability rules.
- Does not handle complex attribute combinations or exceptions.
- Must be paired with attribute-specific rules for complete packing logic.

## Output
- A sealed box containing exactly the items required by the active order attributes.
