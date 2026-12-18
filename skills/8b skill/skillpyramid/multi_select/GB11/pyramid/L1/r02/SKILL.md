---
name: multi-select-gb11-r02
description: |
  Skill: Gift Box Packing Policy with conditional item inclusion
---

# Gift Box Packing Policy

## Purpose
Apply conditional item inclusion rules based on order attributes to pack a gift box.

## When to Use
- When packing a gift box with conditional requirements for items like cookies, cushioning pads, and tasting samples.
- When attributes like `member`, `courier`, and `gift_wrap` determine item inclusion.

## Inputs / Expected Context
- Order attributes: `member`, `courier`, `gift_wrap`, `first_order`
- Shelf items: `b` (Cookies), `f` (Extra cushioning pad), `d` (Tasting sample), `c` (Birthday card)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: member is true | provides: pack item b]
2. [reuse skill: conditional-item-inclusion | when: courier is true | provides: pack item f]
3. [reuse skill: conditional-item-inclusion | when: gift_wrap is false | provides: pack item d]
4. Seal the box only after confirming all required items are included.

## Verification
- Confirm items `b`, `f`, and `d` are packed exactly once when their respective attributes are true.
- Ensure items are excluded when attributes are false.
- Validate sealing occurs only with the correct items in the box.

## Constraints / Guardrails
- Only applies to explicitly defined items and attributes.
- Does not handle complex attribute combinations or exceptions.
- Must be paired with attribute-specific rules for complete packing logic.

## Output
- A sealed box containing exactly the required items based on attribute values.
