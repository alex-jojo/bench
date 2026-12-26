---
name: multi-select-gb03-r19
description: |
  Gift Box Packing with Conditional Inclusion Delegation
---

# Gift Box Packing with Conditional Inclusion

## Purpose
Pack a gift box using attribute-based conditional inclusion for specific items, delegating logic to a shared skill while handling unconditionally required items.

## When to Use
Used during gift box packing when order attributes like `birthday`, `gift_wrap`, or `courier` are present, and items `a` (Tea) and `b` (Cookies) must be included regardless of attributes.

## Inputs / Expected Context
- Current order attributes: `birthday`, `gift_wrap`, `courier`.
- Shelf items available for inclusion.
- Items `a` (Tea) and `b` (Cookies) are required by default.

## Workflow
1. [reuse skill: conditional-item-inclusion | when: evaluating order attributes | provides: conditional item inclusion logic]
2. Pack `a` (Tea) and `b` (Cookies) unconditionally.
3. Exclude `y` (Coaster) explicitly.
4. Seal the box only when all required items are included and no unneeded items are present.

## Verification
- Confirm item `c` (Birthday card) is included via shared skill when `birthday` is true.
- Confirm item `e` (Decorative ribbon) is included via shared skill when `gift_wrap` is true.
- Confirm item `f` (Extra cushioning pad) is included via shared skill when `courier` is true.
- Ensure `a` and `b` are packed as per step 2.
- Ensure `y` is excluded as per step 3.

## Constraints / Guardrails
- Relies entirely on `conditional-item-inclusion` for `birthday`, `gift_wrap`, and `courier` logic.
- Items `a` and `b` are packed unconditionally but may require additional attribute validation.
- Failed tasks may include unneeded items or omit required ones if shared skill fails.

## Output
A sealed gift box containing items based on order attributes (via shared logic) and unconditionally required items `a` and `b`, with `y` explicitly excluded.
