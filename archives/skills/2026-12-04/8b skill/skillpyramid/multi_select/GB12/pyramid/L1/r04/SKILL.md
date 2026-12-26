---
name: multi-select-gb12-r04
description: |
  Applies conditional item inclusion rules for birthday orders with gift wrapping disabled
---

# Gift Box Packing for Birthday Orders (No Gift Wrap)

## Purpose
Packs a gift box for birthday orders when gift wrapping is not requested, using attribute-based item inclusion logic.

## When to Use
- When `birthday` is true and `gift_wrap` is false
- When the box must contain exactly the items specified by active order attributes

## Inputs / Expected Context
- `birthday` (boolean): Must be true for this skill to apply
- `gift_wrap` (boolean): Must be false for this skill to apply
- `member` (boolean): Customer membership status
- `first_order` (boolean): Whether this is the customer's first purchase

## Workflow
1. **Reuse conditional inclusion rules**:  
   [reuse skill: conditional-item-inclusion-based-on-order-attributes | when: `member`, `first_order`, `birthday`, or `gift_wrap` are true | provides: item inclusion logic]  
2. **Verify exact match**: Ensure the box contains only items specified by the active attributes (no extras, no omissions).  
3. **Seal** when the box meets the criteria.

## Verification
- Confirm the box contains exactly the items required by the active attributes (e.g., `c` for birthday, `d` for first_order, etc.).
- Ensure no items outside the shared logic (like `e`) are included when `gift_wrap` is false.

## Constraints / Guardrails
- This skill only applies when `birthday` is true and `gift_wrap` is false.
- Items not covered by the shared skill (e.g., `e`) should not be included unless explicitly required by other rules.
- The shared skill handles all attribute-based inclusion logic; this skill only applies the rules to birthday orders with no gift wrap.

## Output
- A sealed box containing exactly the items required by the active order attributes (e.g., `c` for birthday, `d` for first_order).
