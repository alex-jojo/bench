---
name: multi-select-gb11-r13
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes with Conditional Inclusion
---

# Gift Box Packing Rules Based on Order Attributes

## Purpose
Apply conditional item inclusion logic to pack gift boxes based on order attributes like first_order, courier, gift_wrap, etc.

## When to Use
- When packing gift boxes with conditional item requirements
- When order attributes determine item inclusion/exclusion

## Inputs / Expected Context
- Order slip attributes: first_order, courier, gift_wrap, birthday, member
- Shelf item IDs: a, b, c, d, e, f, x, y

## Workflow
1. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: a] for Tea (a)
2. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: b] for Cookies (b)
3. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: d] for Tasting sample (d)
4. [reuse skill: conditional-item-inclusion | when: courier is true | provides: f] for Extra cushioning pad (f)
5. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: e] for Decorative ribbon (e)
6. [reuse skill: conditional-item-inclusion | when: birthday is true | provides: c] for Birthday card (c)
7. [reuse skill: conditional-item-inclusion | when: member is true | provides: x] for Brand sticker (x)
8. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: y] for Coaster (y)

9. After packing, call seal() to finalize the box

## Verification
- Confirm all required items are included exactly once
- Ensure no unneeded items are present
- Validate that conditional logic matches attribute values

## Constraints / Guardrails
- Only applies to items explicitly defined in the skill
- Requires proper attribute values to trigger inclusion
- Must be used with the conditional-item-inclusion skill

## Output
- Sealed box containing exactly the required items based on order attributes
