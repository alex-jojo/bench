---
name: multi-select-gb11-r15
description: |
  Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion
---

# Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion  

## Purpose
Apply conditional item inclusion rules for gift box packing based on order attributes like `birthday`, `gift_wrap`, and others.

## When to Use
- When packing gift boxes with conditional item requirements
- When order attributes like `birthday` or `gift_wrap` influence item inclusion

## Inputs / Expected Context
- Order attributes: `birthday` (bool), `gift_wrap` (bool), `first_order` (bool), `courier` (bool), `member` (bool)
- Shelf item IDs: `a` (Tea), `b` (Cookies), `c` (Birthday card), `e` (Decorative ribbon)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: birthday is true | provides: pack item c]
2. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack item e]
3. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack item b]
4. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack item a (untested)]
5. Seal the box only after including exactly the required items (no extra units or missing items).

## Verification
- Confirm items `c`, `e`, and `b` are packed when `birthday` and `gift_wrap` are true.
- Ensure item `a` is only included when `gift_wrap` is true (untested).
- Validate no additional items are included in the final box.

## Constraints / Guardrails
- Only applies to items explicitly defined in the skill's applicability rules.
- Does not handle items `d`, `f`, `x`, or `y` due to lack of evidence.
- Requires pairing with `conditional-item-inclusion` for complete logic.

## Output
- A sealed box containing items `c`, `e`, and `b` when `birthday` and `gift_wrap` are true.
- May include item `a` if `gift_wrap` is true (untested).
