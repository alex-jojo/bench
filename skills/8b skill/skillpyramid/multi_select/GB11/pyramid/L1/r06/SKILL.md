---
name: multi-select-gb11-r06
description: |
  Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion
---

# Gift Box Packing Rules Based on Order Attributes

## Purpose
Apply conditional item inclusion logic to pack gift boxes based on order attributes like `gift_wrap` and `birthday`.

## When to Use
- When packing gift boxes with conditional requirements for items `a`, `b`, `d`, `c`, and `e`.
- When `gift_wrap` and `birthday` attributes influence item inclusion.

## Inputs / Expected Context
- Order attributes: `gift_wrap`, `birthday`, `courier`
- Shelf item IDs: `a`, `b`, `d`, `c`, `e`

## Workflow
1. [reuse skill: conditional-item-inclusion | when: gift_wrap is false | provides: pack a, b, d]
2. [reuse skill: conditional-item-inclusion | when: gift_wrap is false | provides: exclude e]
3. [reuse skill: conditional-item-inclusion | when: birthday is true | provides: pack c]
4. Seal the box after verifying all required items are included exactly once.

## Verification
- Confirm `a`, `b`, and `d` are packed when `gift_wrap` is false.
- Ensure `e` is excluded when `gift_wrap` is false.
- Validate `c` is included only when `birthday` is true.
- Confirm no extra or missing units in the final box.

## Constraints / Guardrails
- Requires `conditional-item-inclusion` skill for attribute-based decisions.
- Does not handle items `f`, `x`, `y` due to untested logic.
- Must be paired with attribute-specific rules for complete packing logic.

## Output
- A gift box containing exactly the required items based on order attributes.
