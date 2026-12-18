---
name: multi-select-gb05-r17
description: |
  Gift Box Packing Skill (Provisional)
---

# Gift Box Packing Skill (Provisional)

## Applicability Rules
- **a (Tea)**: Required when `member` is true.
- **b (Cookies)**: Required when `member` is true.
- **c (Birthday card)**: Included when `birthday` is true or `member` is true.
- **d (Tasting sample)**: Included when `gift_wrap` is true.
- **e (Decorative ribbon)**: Included when `gift_wrap` is true.
- **x (Brand sticker)**: Included when `member` is true.
- **y (Coaster)**: Included when `first_order` is true.

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-packing-based-on-order-attributes | when: order attributes are available | provides: conditional item inclusion]
2. Confirm the box contains exactly one unit of every required item based on the evaluated attributes.
3. Seal the box only after verifying no extras or omissions.

## Verification
- Confirm all packed items match the order attributes' truth values.
- Ensure no unneeded items are included.
- Validate that items tied to multiple attributes are included based on their conditions.

## Constraints / Guardrails
- Items are only included if their inclusion condition is explicitly met.
- Must follow the exact item-attribute mappings defined in this skill.
- No item is required unless explicitly linked to an attribute.

## Output
- A box containing exactly one unit of every item required by the order attributes.
- No unneeded items included.
- Ready for sealing when all requirements are met.
