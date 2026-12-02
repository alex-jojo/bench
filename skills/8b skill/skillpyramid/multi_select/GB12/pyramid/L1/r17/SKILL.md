---
name: multi-select-gb12-r17
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes with Reuse
---

# Gift Box Packing Rules Based on Order Attributes with Reuse

## Purpose
Determines gift box contents by reusing conditional item inclusion logic from a shared skill, with specific handling for untested items.

## When to Use
- When packing a gift box with `birthday`, `gift_wrap`, `member`, or `first_order` attributes set to true.

## Inputs / Expected Context
- `member` (boolean): Indicates if the customer is a store member.
- `first_order` (boolean): Indicates if this is the customer's first purchase.
- `birthday` (boolean): Indicates if the order is for a birthday occasion.
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.

## Workflow
1. [reuse skill: conditional-item-inclusion-based-on-order-attributes | when: `member`, `first_order`, `birthday`, or `gift_wrap` is true | provides: item inclusion rules]
2. Pack all items returned by the shared skill.
3. Seal the box **only** when it contains exactly the required items (no extras, no omissions).

## Verification
- Confirm the box contains exactly the items specified by the shared skill's logic (a, b, c, d, e) and excludes f, x, y unless explicitly required by other attributes.

## Constraints / Guardrails
- Relies on the shared skill for core conditional logic; untested items (f, x, y) are excluded by default.
- Does not handle `courier`-specific rules, which are managed by higher-level skills.

## Output
- A list of items required based on the active order attributes (a, b, c, d, e), with exclusion of f, x, y unless explicitly required.
