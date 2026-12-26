---
name: multi-select-gb12-r13
description: |
  Skill: Gift Box Packing Policy for Profile-09 with conditional item inclusion
---

# Gift Box Packing Policy for Profile-09 with Conditional Item Inclusion

## Purpose
Applies conditional item inclusion rules for Profile-09, leveraging shared logic for order attributes.

## When to Use
- When packing a gift box for Profile-09 with `gift_wrap`, `birthday`, `member`, or `first_order` attributes set to true.

## Inputs / Expected Context
- `member` (boolean): Indicates if the customer is a store member.
- `first_order` (boolean): Indicates if this is the customer's first purchase.
- `birthday` (boolean): Indicates if the order is for a birthday occasion.
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.

## Workflow
1. [reuse skill: conditional-item-inclusion-based-on-order-attributes | when: `gift_wrap`, `birthday`, `member`, or `first_order` is true | provides: core item inclusion rules]
2. **Pack items** as specified by the referenced skill.
3. **Seal** only after confirming all required items are included.

## Verification
- Confirm the box contains exactly the items specified by the active attributes (no extras, no omissions).

## Constraints / Guardrails
- This skill delegates to shared logic for core attributes; Profile-09-specific rules are handled by higher-level policies.
- Items not covered by the shared skill (e.g., `d`, `f`, `x`, `y`) should not be included unless explicitly required by other logic.

## Output
- A list of items required based on the active order attributes and Profile-09-specific policies.
